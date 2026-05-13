from celery import Celery
from app.services.dropbox_service import DropboxService
from app.services.raw_processor import RawProcessor
from app.core.preset_manager import PresetManager
import os
import tempfile
import logging

# Set up logging
logger = logging.getLogger(__name__)

# Initialize Celery
app = Celery('photo_tasks', broker=os.environ.get('REDIS_URL', 'redis://localhost:6379/0'))

@app.task(bind=True, max_retries=3)
def process_photo_task(self, client_id: str, raw_path: str, access_token: str, config_path: str):
    """
    1. Download RAW from Dropbox
    2. Resolve Preset
    3. Process RAW -> JPEG
    4. Upload & Archive
    """
    dbx = DropboxService(access_token)
    pm = PresetManager(config_path)
    processor = RawProcessor()
    
    filename = os.path.basename(raw_path)
    
    try:
        # Use temporary directory for processing
        with tempfile.TemporaryDirectory() as tmpdir:
            local_raw = os.path.join(tmpdir, "input.ARW")
            local_out = os.path.join(tmpdir, "output.jpeg")
            
            # Download RAW
            logger.info(f"Downloading {raw_path}...")
            raw_content = dbx.download_file(raw_path)
            with open(local_raw, "wb") as f:
                f.write(raw_content)
                
            # Get Preset path
            xmp_path = pm.get_preset(client_id)
            if not xmp_path:
                raise ValueError(f"No preset found for client {client_id}")
            
            # Process
            logger.info(f"Processing {filename} with preset {xmp_path}...")
            processor.process_raw(local_raw, xmp_path, local_out)
            
            # Upload JPEG
            base_name = os.path.splitext(filename)[0]
            out_path = f"/Out/{base_name}.jpeg"
            
            logger.info(f"Uploading {out_path}...")
            with open(local_out, "rb") as f:
                jpeg_content = f.read()
                dbx.upload_file(jpeg_content, out_path)
                
            # Archive ARW
            archive_path = f"/Archive/{filename}"
            logger.info(f"Archiving {raw_path} to {archive_path}...")
            dbx.move_file(raw_path, archive_path)
            
            return True
            
    except Exception as e:
        logger.error(f"Error processing {raw_path}: {e}")
        
        # Quarantine the file
        try:
            quarantine_path = f"/Quarantine/{filename}"
            logger.info(f"Moving {raw_path} to quarantine: {quarantine_path}")
            dbx.move_file(raw_path, quarantine_path)
        except Exception as q_err:
            logger.error(f"Failed to quarantine {raw_path}: {q_err}")
            
        raise self.retry(exc=e)

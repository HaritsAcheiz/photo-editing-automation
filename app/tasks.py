from celery import Celery
from app.services.dropbox_service import DropboxService
from app.services.raw_processor import RawProcessor
from app.core.preset_manager import PresetManager
import os
import tempfile
import logging
import shutil

# Set up logging
logger = logging.getLogger(__name__)

# Initialize Celery
app = Celery('photo_tasks', broker=os.environ.get('REDIS_URL', 'redis://localhost:6379/0'))

@app.task(bind=True, max_retries=3)
def process_photo_task(self, client_id: str, raw_path: str, access_token: str, config_path: str):
    """
    1. Download RAW from Dropbox
    2. Resolve Preset
    3. Process RAW -> JPEG (using sidecar approach)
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
            
            # Sidecar approach: copy XMP to tmpdir/input.ARW.xmp
            local_xmp = f"{local_raw}.xmp"
            logger.info(f"Using preset {xmp_path} as sidecar {local_xmp}")
            shutil.copy2(xmp_path, local_xmp)
            
            # Process (don't pass xmp_path explicitly, darktable-cli will pick up the sidecar)
            logger.info(f"Processing {filename}...")
            processor.process_raw(local_raw, None, local_out)
            
            # darktable-cli might export to .jpg instead of .jpeg if it's version 5+
            actual_out = local_out
            if not os.path.exists(actual_out):
                # Check for .jpg
                alt_out = os.path.splitext(local_out)[0] + ".jpg"
                if os.path.exists(alt_out):
                    actual_out = alt_out
                else:
                    raise RuntimeError(f"Output file not found: {local_out}")

            # Upload JPEG
            base_name = os.path.splitext(filename)[0]
            out_folder = pm.get_output_folder(client_id)
            out_path = f"{out_folder}/{base_name}.jpeg"
            
            logger.info(f"Uploading {out_path}...")
            with open(actual_out, "rb") as f:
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
            # Avoid self-quarantine move if already in Quarantine
            if not raw_path.startswith("/Quarantine"):
                logger.info(f"Moving {raw_path} to quarantine: {quarantine_path}")
                dbx.move_file(raw_path, quarantine_path)
        except Exception as q_err:
            logger.error(f"Failed to quarantine {raw_path}: {q_err}")
            
        raise self.retry(exc=e)

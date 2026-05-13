from celery import Celery
from app.services.dropbox_service import DropboxService
from app.services.raw_processor import RawProcessor
from app.core.preset_manager import PresetManager
import os
import tempfile

# Initialize Celery
app = Celery('photo_tasks', broker=os.environ.get('REDIS_URL', 'redis://localhost:6379/0'))

@app.task
def process_photo_task(client_id: str, raw_path: str, access_token: str, config_path: str):
    """
    1. Download RAW from Dropbox
    2. Resolve Preset
    3. Process RAW -> JPEG
    4. (Upload & Archive - next task)
    """
    dbx = DropboxService(access_token)
    pm = PresetManager(config_path)
    processor = RawProcessor()
    
    # Use temporary directory for processing
    with tempfile.TemporaryDirectory() as tmpdir:
        local_raw = os.path.join(tmpdir, "input.ARW")
        local_out = os.path.join(tmpdir, "output.jpeg")
        local_xmp = os.path.join(tmpdir, "preset.xmp")
        
        # Download RAW
        raw_content = dbx.download_file(raw_path)
        with open(local_raw, "wb") as f:
            f.write(raw_content)
            
        # Get Preset path (in a real app, we might download the XMP from Dropbox too)
        # For now we assume local XMP or we'd download it
        xmp_path = pm.get_preset(client_id)
        
        # Process
        # Note: In a real scenario we'd handle the XMP file location properly
        # For the sake of this task, we mock/assume it exists where pm says
        processor.process_raw(local_raw, xmp_path, local_out)
        
        # Upload JPEG
        filename = os.path.basename(raw_path)
        base_name = os.path.splitext(filename)[0]
        out_path = f"/Out/{base_name}.jpeg"
        
        with open(local_out, "rb") as f:
            jpeg_content = f.read()
            dbx.upload_file(jpeg_content, out_path)
            
        # Archive ARW
        archive_path = f"/Archive/{filename}"
        dbx.move_file(raw_path, archive_path)
        
        return True

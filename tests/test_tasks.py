import pytest
from unittest.mock import patch, MagicMock
from app.tasks import process_photo_task

@patch('app.tasks.DropboxService')
@patch('app.tasks.PresetManager')
@patch('app.tasks.RawProcessor')
@patch('os.remove')
@patch('os.makedirs')
def test_process_photo_task_success(
    mock_makedirs,
    mock_remove,
    mock_raw_processor_cls,
    mock_preset_manager_cls,
    mock_dropbox_service_cls
):
    # Setup mocks
    mock_dropbox = mock_dropbox_service_cls.return_value
    mock_preset = mock_preset_manager_cls.return_value
    mock_processor = mock_raw_processor_cls.return_value
    
    mock_dropbox.download_file.return_value = b"raw_data"
    mock_preset.get_preset.return_value = "client_preset.xmp"
    mock_processor.process_raw.return_value = "local_out.jpeg"
    
    # Execute task
    result = process_photo_task(
        client_id="client_a",
        raw_path="/In/photo.ARW",
        access_token="fake_token",
        config_path="fake_config.yaml"
    )
    
    # Verify
    assert result == True
    mock_dropbox.download_file.assert_called_once_with("/In/photo.ARW")
    mock_processor.process_raw.assert_called_once()
    # In a real scenario we'd verify upload too, but that's next task

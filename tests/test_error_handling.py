import pytest
from unittest.mock import patch, MagicMock
from app.tasks import process_photo_task
from celery.exceptions import Retry

@patch('app.tasks.DropboxService')
@patch('app.tasks.PresetManager')
@patch('app.tasks.RawProcessor')
def test_process_photo_task_quarantine_on_failure(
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
    
    # Simulate a processing failure
    mock_processor.process_raw.side_effect = Exception("Processing failed")
    
    # Mock the bound task instance's retry method
    with patch.object(process_photo_task, 'retry', side_effect=Retry()) as mock_retry:
        with pytest.raises(Retry):
            # When calling a bound task, we don't pass 'self' - Celery does.
            process_photo_task(
                client_id="client_a",
                raw_path="/In/photo.ARW",
                access_token="fake_token",
                config_path="fake_config.yaml"
            )
        
        # Verify move to quarantine was called
        mock_dropbox.move_file.assert_called_once_with("/In/photo.ARW", "/Quarantine/photo.ARW")
        # Verify retry was called
        mock_retry.assert_called_once()

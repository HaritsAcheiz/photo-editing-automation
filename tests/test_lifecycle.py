import pytest
from unittest.mock import patch, MagicMock, mock_open
from app.tasks import process_photo_task

@patch('app.tasks.DropboxService')
@patch('app.tasks.PresetManager')
@patch('app.tasks.RawProcessor')
@patch('app.tasks.tempfile.TemporaryDirectory')
def test_process_photo_task_full_lifecycle(
    mock_tmpdir_cls,
    mock_raw_processor_cls,
    mock_preset_manager_cls,
    mock_dropbox_service_cls
):
    # Setup mocks
    mock_dropbox = mock_dropbox_service_cls.return_value
    mock_preset = mock_preset_manager_cls.return_value
    mock_processor = mock_raw_processor_cls.return_value
    
    # Mock tempdir
    mock_tmpdir = mock_tmpdir_cls.return_value.__enter__.return_value
    # mock_tmpdir is just a string in real use, but here it's a mock
    # Let's just mock the os.path.join calls indirectly by mocking the file operations
    
    mock_dropbox.download_file.return_value = b"raw_data"
    mock_preset.get_preset.return_value = "client_preset.xmp"
    
    # Mocking open for local files
    m = mock_open(read_data=b"jpeg_data")
    with patch('app.tasks.open', m):
        # Execute task
        result = process_photo_task(
            client_id="client_a",
            raw_path="/In/photo.ARW",
            access_token="fake_token",
            config_path="fake_config.yaml"
        )
    
    # Verify download
    mock_dropbox.download_file.assert_called_once_with("/In/photo.ARW")
    
    # Verify processing
    mock_processor.process_raw.assert_called_once()
    
    # Verify upload of JPEG (expected behavior)
    # The output path should be something like /Out/photo.jpeg
    mock_dropbox.upload_file.assert_called_once()
    args, kwargs = mock_dropbox.upload_file.call_args
    assert args[0] == b"jpeg_data"
    assert args[1].startswith("/Out/")
    assert args[1].endswith(".jpeg")
    
    # Verify move of ARW (archival)
    # The archive path should be something like /Archive/photo.ARW
    mock_dropbox.move_file.assert_called_once()
    args, kwargs = mock_dropbox.move_file.call_args
    assert args[0] == "/In/photo.ARW"
    assert args[1].startswith("/Archive/")

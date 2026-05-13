import pytest
from unittest.mock import MagicMock, patch
from app.services.dropbox_service import DropboxService

@pytest.fixture
def dropbox_service():
    with patch('dropbox.Dropbox'):
        return DropboxService(access_token="fake_token")

def test_upload_file(dropbox_service):
    # Mock files_upload
    dropbox_service.client.files_upload.return_value = MagicMock()
    
    dropbox_service.upload_file(b"data", "/Out/photo.jpeg")
    dropbox_service.client.files_upload.assert_called_once()
    args, kwargs = dropbox_service.client.files_upload.call_args
    assert args[0] == b"data"
    assert args[1] == "/Out/photo.jpeg"

def test_move_file(dropbox_service):
    # Mock files_move_v2
    dropbox_service.client.files_move_v2.return_value = MagicMock()
    
    dropbox_service.move_file("/In/photo.ARW", "/Archive/photo.ARW")
    dropbox_service.client.files_move_v2.assert_called_once_with(
        "/In/photo.ARW", "/Archive/photo.ARW"
    )

import pytest
from unittest.mock import MagicMock, patch
from app.services.dropbox_service import DropboxService

@pytest.fixture
def dropbox_service():
    with patch('dropbox.Dropbox'):
        return DropboxService(access_token="fake_token")

def test_list_folder(dropbox_service):
    # Mock the return value of files_list_folder
    mock_entry = MagicMock()
    mock_entry.name = "test_file.arw"
    
    mock_result = MagicMock()
    mock_result.entries = [mock_entry]
    
    dropbox_service.client.files_list_folder.return_value = mock_result
    
    files = dropbox_service.list_folder("/test_path")
    assert "test_file.arw" in files
    dropbox_service.client.files_list_folder.assert_called_once_with("/test_path")

def test_download_file(dropbox_service):
    # Mock the return value of files_download
    mock_metadata = MagicMock()
    mock_response = MagicMock()
    mock_response.content = b"fake_content"
    
    dropbox_service.client.files_download.return_value = (mock_metadata, mock_response)
    
    content = dropbox_service.download_file("/test_path/test_file.arw")
    assert content == b"fake_content"
    dropbox_service.client.files_download.assert_called_once_with("/test_path/test_file.arw")

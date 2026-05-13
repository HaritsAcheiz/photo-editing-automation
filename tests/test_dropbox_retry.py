import pytest
from unittest.mock import MagicMock, patch
from app.services.dropbox_service import DropboxService
from dropbox.exceptions import ApiError

@pytest.fixture
def mock_client():
    with patch('dropbox.Dropbox') as mock:
        yield mock.return_value

def test_dropbox_service_retry_success(mock_client):
    service = DropboxService(access_token="fake_token", max_retries=3)
    
    # Mock a failure then success
    mock_entry = MagicMock()
    mock_entry.name = "file.arw"
    mock_client.files_list_folder.side_effect = [
        ApiError("request_id", "error_body", "user_message", "error_context"),
        MagicMock(entries=[mock_entry])
    ]
    
    with patch('time.sleep'): # Avoid waiting during tests
        files = service.list_folder("/path")
        assert "file.arw" in files
        assert mock_client.files_list_folder.call_count == 2

def test_dropbox_service_retry_failure(mock_client):
    service = DropboxService(access_token="fake_token", max_retries=3)
    
    # Mock persistent failure
    mock_client.files_list_folder.side_effect = ApiError(
        "request_id", "error_body", "user_message", "error_context"
    )
    
    with patch('time.sleep'):
        with pytest.raises(ApiError):
            service.list_folder("/path")
        
        assert mock_client.files_list_folder.call_count == 3

def test_dropbox_service_unexpected_error(mock_client):
    service = DropboxService(access_token="fake_token")
    
    mock_client.files_list_folder.side_effect = Exception("Unexpected")
    
    with pytest.raises(Exception) as excinfo:
        service.list_folder("/path")
    assert str(excinfo.value) == "Unexpected"

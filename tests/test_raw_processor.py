import pytest
from unittest.mock import patch, MagicMock
from app.services.raw_processor import RawProcessor
import subprocess

@pytest.fixture
def raw_processor():
    return RawProcessor()

def test_process_raw_success(raw_processor):
    # Mock subprocess.run to simulate successful darktable-cli execution
    with patch('subprocess.run') as mock_run:
        mock_run.return_value = MagicMock(returncode=0)
        
        result_path = raw_processor.process_raw(
            raw_path="test.ARW",
            xmp_path="test.XMP",
            output_path="test.jpeg"
        )
        
        assert result_path == "test.jpeg"
        mock_run.assert_called_once()
        args = mock_run.call_args[0][0]
        assert "darktable-cli" in args
        assert "test.ARW" in args
        assert "test.XMP" in args
        assert "test.jpeg" in args

def test_process_raw_binary_not_found(raw_processor):
    # Mock subprocess.run to raise FileNotFoundError
    with patch('subprocess.run') as mock_run:
        mock_run.side_effect = FileNotFoundError()
        
        with pytest.raises(RuntimeError, match="Binary not found: darktable-cli"):
            raw_processor.process_raw(
                raw_path="test.ARW",
                xmp_path="test.XMP",
                output_path="test.jpeg"
            )

def test_process_raw_failure(raw_processor):
    # Mock subprocess.run to raise CalledProcessError
    with patch('subprocess.run') as mock_run:
        mock_run.side_effect = subprocess.CalledProcessError(
            returncode=1,
            cmd="darktable-cli",
            stderr=b"Error processing"
        )
        
        with pytest.raises(RuntimeError, match="darktable-cli failed: Error processing"):
            raw_processor.process_raw(
                raw_path="test.ARW",
                xmp_path="test.XMP",
                output_path="test.jpeg"
            )

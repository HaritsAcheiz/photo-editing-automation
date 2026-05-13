import dropbox
from dropbox.files import WriteMode
import logging
import time
from dropbox.exceptions import ApiError

logger = logging.getLogger(__name__)

class DropboxService:
    def __init__(self, access_token: str, max_retries: int = 3):
        self.client = dropbox.Dropbox(access_token)
        self.max_retries = max_retries

    def _execute_with_retry(self, func, *args, **kwargs):
        retries = 0
        while retries < self.max_retries:
            try:
                return func(*args, **kwargs)
            except ApiError as e:
                retries += 1
                if retries >= self.max_retries:
                    logger.error(f"Dropbox API call failed after {retries} retries: {e}")
                    raise
                logger.warning(f"Dropbox API call failed, retrying ({retries}/{self.max_retries}): {e}")
                time.sleep(2 ** retries) # Exponential backoff
            except Exception as e:
                logger.error(f"Unexpected error during Dropbox API call: {e}")
                raise

    def list_folder(self, path: str):
        result = self._execute_with_retry(self.client.files_list_folder, path)
        return [entry.name for entry in result.entries]

    def download_file(self, path: str):
        metadata, response = self._execute_with_retry(self.client.files_download, path)
        return response.content

    def upload_file(self, f: bytes, path: str, mode=WriteMode.overwrite):
        return self._execute_with_retry(self.client.files_upload, f, path, mode=mode)

    def move_file(self, from_path: str, to_path: str):
        return self._execute_with_retry(self.client.files_move_v2, from_path, to_path)

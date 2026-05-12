import dropbox

class DropboxService:
    def __init__(self, access_token: str):
        self.client = dropbox.Dropbox(access_token)

    def list_folder(self, path: str):
        result = self.client.files_list_folder(path)
        return [entry.name for entry in result.entries]

    def download_file(self, path: str):
        metadata, response = self.client.files_download(path)
        return response.content

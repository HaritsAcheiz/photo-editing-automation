import yaml

class PresetManager:
    def __init__(self, config_path: str):
        self.config_path = config_path
        self.config = self._load_config()

    def _load_config(self):
        with open(self.config_path, "r") as f:
            return yaml.safe_load(f)

    def get_preset(self, client_id: str) -> str:
        client_config = self.config.get("clients", {}).get(client_id)
        if not client_config:
            raise ValueError(f"No preset found for client: {client_id}")
        return client_config.get("preset")

    def get_output_folder(self, client_id: str) -> str:
        client_config = self.config.get("clients", {}).get(client_id)
        if not client_config:
            raise ValueError(f"No config found for client: {client_id}")
        return client_config.get("output_folder")

import pytest
import yaml
import os
from app.core.preset_manager import PresetManager

@pytest.fixture
def config_file(tmp_path):
    config = {
        "clients": {
            "client_a": {
                "preset": "presets/client_a_style.xmp",
                "output_folder": "/Finished/ClientA"
            },
            "client_b": {
                "preset": "presets/client_b_v2.xmp",
                "output_folder": "/Finished/ClientB"
            }
        }
    }
    config_path = tmp_path / "config.yaml"
    with open(config_path, "w") as f:
        yaml.dump(config, f)
    return str(config_path)

def test_resolve_preset_success(config_file):
    manager = PresetManager(config_file)
    preset = manager.get_preset("client_a")
    assert preset == "presets/client_a_style.xmp"

def test_resolve_preset_not_found(config_file):
    manager = PresetManager(config_file)
    with pytest.raises(ValueError, match="No preset found for client: unknown_client"):
        manager.get_preset("unknown_client")

def test_get_output_folder(config_file):
    manager = PresetManager(config_file)
    folder = manager.get_output_folder("client_b")
    assert folder == "/Finished/ClientB"

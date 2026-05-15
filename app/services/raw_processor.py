import subprocess
import os
from typing import Optional

class RawProcessor:
    def __init__(self, binary_path: str = "darktable-cli"):
        self.binary_path = binary_path

    def process_raw(self, raw_path: str, xmp_path: Optional[str], output_path: str) -> str:
        """
        Processes a RAW file using an XMP preset and exports it to the output path.
        If xmp_path is None, darktable-cli will look for a sidecar file.
        """
        command = [self.binary_path, raw_path]
        
        if xmp_path:
            command.append(xmp_path)
            
        command.append(output_path)
        
        try:
            result = subprocess.run(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=True
            )
            return output_path
        except subprocess.CalledProcessError as e:
            error_msg = e.stderr.decode() if e.stderr else "Unknown error"
            raise RuntimeError(f"darktable-cli failed: {error_msg}")
        except FileNotFoundError:
            raise RuntimeError(f"Binary not found: {self.binary_path}")

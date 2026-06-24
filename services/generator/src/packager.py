import io
import zipfile
from typing import Dict

class Packager:
    def package(self, files: Dict[str, str]) -> bytes:
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for filepath, content in files.items():
                zipf.writestr(filepath, content)
        return zip_buffer.getvalue()

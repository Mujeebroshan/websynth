import pytest
import zipfile
from apps.gateway.src.services.zip_builder import ZipBuilderService

def test_zip_builder():
    service = ZipBuilderService()
    files = {"index.html": "<h1>Test</h1>"}
    zip_buffer = service.create_project_zip("test", files, "html")
    
    # Verify zip structure
    with zipfile.ZipFile(zip_buffer, "r") as zf:
        namelist = zf.namelist()
        assert "package.json" in namelist
        assert "index.html" in namelist

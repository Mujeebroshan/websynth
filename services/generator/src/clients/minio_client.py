import os
from minio import Minio
import json
import io

class MinioClient:
    def __init__(self):
        endpoint = os.getenv("MINIO_ENDPOINT", "localhost:9000")
        access_key = os.getenv("MINIO_ACCESS_KEY", "admin")
        secret_key = os.getenv("MINIO_SECRET_KEY", "admin123")
        self.client = Minio(
            endpoint,
            access_key=access_key,
            secret_key=secret_key,
            secure=False
        )
        self.bucket = "websynth-assets"
        if not self.client.bucket_exists(self.bucket):
            self.client.make_bucket(self.bucket)

    def get_analysis_result(self, project_id: str) -> dict:
        # According to analyzer, it saves to:
        # websynth-assets/{project_id}/analysis_result.json
        object_name = f"{project_id}/analysis_result.json"
        response = self.client.get_object(self.bucket, object_name)
        return json.loads(response.read().decode('utf-8'))
        
    def upload_zip(self, project_id: str, zip_bytes: bytes) -> str:
        object_name = f"{project_id}/output/output.zip"
        self.client.put_object(
            self.bucket,
            object_name,
            io.BytesIO(zip_bytes),
            len(zip_bytes),
            content_type="application/zip"
        )
        return object_name

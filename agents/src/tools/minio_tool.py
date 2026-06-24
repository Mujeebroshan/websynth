import os
import json
import io
from minio import Minio
from typing import Optional

class MinioTool:
    def __init__(self):
        self.client = Minio(
            os.getenv("MINIO_ENDPOINT", "minio:9000"),
            access_key=os.getenv("MINIO_ACCESS_KEY", "admin"),
            secret_key=os.getenv("MINIO_SECRET_KEY", "admin123"),
            secure=False
        )
        self.bucket = "websynth-assets"
        
        if not self.client.bucket_exists(self.bucket):
            try:
                self.client.make_bucket(self.bucket)
            except Exception:
                pass

    def object_exists(self, object_name: str) -> bool:
        if object_name.startswith(f"minio://{self.bucket}/"):
            object_name = object_name.replace(f"minio://{self.bucket}/", "")
        try:
            self.client.stat_object(self.bucket, object_name)
            return True
        except Exception:
            return False
            
    def read_json(self, object_name: str) -> Optional[dict]:
        if object_name.startswith(f"minio://{self.bucket}/"):
            object_name = object_name.replace(f"minio://{self.bucket}/", "")
        try:
            response = self.client.get_object(self.bucket, object_name)
            data = json.loads(response.read().decode('utf-8'))
            response.close()
            response.release_conn()
            return data
        except Exception:
            return None
            
    def write_json(self, object_name: str, data: dict) -> str:
        if object_name.startswith(f"minio://{self.bucket}/"):
            object_name = object_name.replace(f"minio://{self.bucket}/", "")
        json_bytes = json.dumps(data).encode('utf-8')
        self.client.put_object(
            self.bucket,
            object_name,
            io.BytesIO(json_bytes),
            length=len(json_bytes),
            content_type="application/json"
        )
        return f"minio://{self.bucket}/{object_name}"

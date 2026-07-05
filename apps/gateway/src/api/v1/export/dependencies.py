from fastapi import Depends, HTTPException
from ...services.zip_builder import ZipBuilderService

def get_zip_builder() -> ZipBuilderService:
    return ZipBuilderService()
    
# We will inject DB dependencies here once the database models are connected
def get_project_files_mock(project_id: str) -> dict:
    # In a real scenario, this fetches from PostgreSQL / MinIO
    if project_id == "mock-123":
        return {
            "src/app/page.tsx": "export default function Page() { return <div>Mock Page</div>; }",
            "src/app/globals.css": "@tailwind base;\n@tailwind components;\n@tailwind utilities;"
        }
    return {}

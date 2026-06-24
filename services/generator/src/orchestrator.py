import jinja2
from src.models.analysis_result import AnalysisResult
from src.clients.llm_client import LLMClient
from src.clients.minio_client import MinioClient
from src.generators.html.html_generator import HTMLGenerator
from src.generators.nextjs.nextjs_generator import NextJSGenerator
from src.packager import Packager

class GeneratorOrchestrator:
    def __init__(self):
        self.llm_client = LLMClient()
        self.minio_client = MinioClient()
        self.packager = Packager()
        
        # Setup Jinja environment
        template_loader = jinja2.FileSystemLoader(searchpath="src/templates")
        self.env = jinja2.Environment(loader=template_loader)
        
        self.html_gen = HTMLGenerator(self.llm_client, self.env)
        self.nextjs_gen = NextJSGenerator(self.llm_client, self.env)

    async def run(self, project_id: str, format: str) -> str:
        # Fetch analysis result from MinIO
        analysis_dict = self.minio_client.get_analysis_result(project_id)
        analysis_result = AnalysisResult(**analysis_dict)
        
        # Generate files based on format
        if format == "html":
            files = await self.html_gen.generate(analysis_result)
        elif format == "nextjs":
            files = await self.nextjs_gen.generate(analysis_result)
        else:
            raise ValueError(f"Unsupported format: {format}")
            
        # Package into zip
        zip_bytes = self.packager.package(files)
        
        # Upload zip to MinIO
        zip_path = self.minio_client.upload_zip(project_id, zip_bytes)
        
        return zip_path

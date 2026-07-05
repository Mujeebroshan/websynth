import jinja2
import json
from src.models.analysis_result import AnalysisResult
from src.clients.llm_client import LLMClient
from src.clients.minio_client import MinioClient
from src.generators.html.html_generator import HTMLGenerator
from src.generators.nextjs.nextjs_generator import NextJSGenerator
from src.packager import Packager
from src.validators.html_validator import validate_html
from src.validators.css_validator import validate_css
from src.validators.react_validator import validate_react
from src.validators.output_validator import OutputValidator
from src.prompts.repair_prompt import REPAIR_SYSTEM_PROMPT
from typing import Optional

class GeneratorOrchestrator:
    def __init__(self, model: Optional[str] = None, api_key: Optional[str] = None):
        self.llm_client = LLMClient(model=model, api_key=api_key)
        self.minio_client = MinioClient()
        self.packager = Packager()
        self.output_validator = OutputValidator()
        
        # Setup Jinja environment
        template_loader = jinja2.FileSystemLoader(searchpath="src/templates")
        self.env = jinja2.Environment(loader=template_loader)
        
        self.html_gen = HTMLGenerator(self.llm_client, self.env)
        self.nextjs_gen = NextJSGenerator(self.llm_client, self.env)

    async def _repair_file(self, filepath: str, code: str, format: str, errors: list) -> str:
        error_str = ", ".join(errors)
        user_prompt = f"Format: {format}\nErrors to fix: {error_str}\n\nCurrent Code:\n{code}\n\nGenerate the fully repaired code based on these errors."
        patched_code = await self.llm_client.generate_completion(REPAIR_SYSTEM_PROMPT, user_prompt, temperature=0.1)
        # remove markdown blocks
        patched_code = patched_code.replace(f"```{format}", "").replace("```html", "").replace("```css", "").replace("```tsx", "").replace("```", "").strip()
        return patched_code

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
            
        # Validation Pass
        pkg_errors = self.output_validator.validate_package(format, files)
        if pkg_errors:
            print(f"Validation failed with package errors: {pkg_errors}")
            # Could repair, but missing files usually means generation logic failed.

        for filename, content in list(files.items()):
            errors = []
            if filename.endswith(".html"):
                if not validate_html(content):
                    errors.append("Invalid HTML syntax or missing required tags")
            elif filename.endswith(".css"):
                if not validate_css(content):
                    errors.append("Invalid CSS syntax")
            elif filename.endswith(".tsx") or filename.endswith(".jsx"):
                if not validate_react(content):
                    errors.append("Invalid React syntax, missing exports/returns")
            
            if errors:
                print(f"Repairing {filename} due to errors: {errors}")
                files[filename] = await self._repair_file(filename, content, format, errors)

        # Package into zip
        zip_bytes = self.packager.package(files)
        
        # Upload zip to MinIO
        zip_path = self.minio_client.upload_zip(project_id, zip_bytes)
        
        return zip_path

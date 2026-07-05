import io
import zipfile
from typing import Dict

class ZipBuilderService:
    def __init__(self):
        pass

    def create_project_zip(self, project_id: str, files: Dict[str, str], output_format: str) -> io.BytesIO:
        """
        Creates an in-memory ZIP archive of the project files.
        """
        zip_buffer = io.BytesIO()
        
        with zipfile.ZipFile(zip_buffer, "a", zipfile.ZIP_DEFLATED, False) as zip_file:
            # Add base files based on format
            if output_format == "nextjs":
                self._add_nextjs_base(zip_file, project_id)
            else:
                self._add_html_base(zip_file, project_id)
                
            # Add generated user files
            for filepath, content in files.items():
                zip_file.writestr(filepath, content)
                
        zip_buffer.seek(0)
        return zip_buffer
        
    def _add_nextjs_base(self, zip_file: zipfile.ZipFile, project_id: str):
        # Add a minimal package.json
        package_json = f"""{{
  "name": "websynth-export-{project_id}",
  "version": "0.1.0",
  "private": true,
  "scripts": {{
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint"
  }},
  "dependencies": {{
    "react": "^19.0.0",
    "react-dom": "^19.0.0",
    "next": "15.0.0",
    "lucide-react": "^0.470.0"
  }},
  "devDependencies": {{
    "typescript": "^5",
    "@types/node": "^20",
    "@types/react": "^19",
    "@types/react-dom": "^19",
    "tailwindcss": "^4.0.0"
  }}
}}"""
        zip_file.writestr("package.json", package_json)
        
        # Add standard tsconfig.json
        tsconfig = """{
  "compilerOptions": {
    "target": "es5",
    "lib": ["dom", "dom.iterable", "esnext"],
    "allowJs": true,
    "skipLibCheck": true,
    "strict": true,
    "noEmit": true,
    "esModuleInterop": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "jsx": "preserve",
    "incremental": true,
    "plugins": [
      {
        "name": "next"
      }
    ],
    "paths": {
      "@/*": ["./src/*"]
    }
  },
  "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx", ".next/types/**/*.ts"],
  "exclude": ["node_modules"]
}"""
        zip_file.writestr("tsconfig.json", tsconfig)

    def _add_html_base(self, zip_file: zipfile.ZipFile, project_id: str):
        # A minimal HTML project doesn't strictly need a package.json,
        # but we could add a simple Vite config or static server
        package_json = f"""{{
  "name": "websynth-html-{project_id}",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {{
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  }},
  "devDependencies": {{
    "vite": "^6.0.0"
  }}
}}"""
        zip_file.writestr("package.json", package_json)

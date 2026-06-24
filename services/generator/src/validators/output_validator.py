import re
from typing import List, Dict, Any

class OutputValidator:
    def validate_breakpoints(self, css_code: str, expected_breakpoints: List[str]) -> List[str]:
        missing = []
        for bp in expected_breakpoints:
            if bp not in css_code:
                # Basic check, real check would parse the CSS AST for media queries
                if not re.search(rf"@media.*{bp}", css_code):
                    missing.append(bp)
        return missing

    def validate_package(self, format: str, files: Dict[str, str]) -> List[str]:
        errors = []
        if format == "html":
            if "index.html" not in files:
                errors.append("Missing index.html")
            if "styles/main.css" not in files:
                errors.append("Missing styles/main.css")
        elif format == "nextjs":
            if "package.json" not in files:
                errors.append("Missing package.json")
            if "app/page.tsx" not in files and "app/page.jsx" not in files and "pages/index.tsx" not in files:
                errors.append("Missing Next.js entry page")
        return errors

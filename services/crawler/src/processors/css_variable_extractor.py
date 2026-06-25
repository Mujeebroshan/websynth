import re

class CssVariableExtractor:
    def extract(self, css_content: str) -> dict:
        variables = {}
        if not css_content:
            return variables
            
        # Regex to find --var-name: value; 
        pattern = re.compile(r'(--[a-zA-Z0-9_-]+)\s*:\s*([^;]+);')
        matches = pattern.findall(css_content)
        
        for name, value in matches:
            variables[name] = value.strip()
            
        return variables

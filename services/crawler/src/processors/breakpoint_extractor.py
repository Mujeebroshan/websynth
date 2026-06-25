import re

class BreakpointExtractor:
    def extract(self, css_content: str) -> list:
        breakpoints = []
        if not css_content:
            return breakpoints
            
        pattern = re.compile(r'@media\s+[^{]+\(\s*(?:min-width|max-width)\s*:\s*([^)]+)\s*\)')
        matches = pattern.findall(css_content)
        
        for bp in matches:
            bp_clean = bp.strip()
            if bp_clean not in breakpoints:
                breakpoints.append(bp_clean)
                
        return breakpoints

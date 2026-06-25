class ScrollBehaviorDetector:
    def detect(self, css_content: str) -> dict:
        behavior = {
            "smooth_scroll": False,
            "snap_type": None,
            "hidden_overflow": False
        }
        
        if not css_content:
            return behavior
            
        css_lower = css_content.lower()
        if "scroll-behavior: smooth" in css_lower:
            behavior["smooth_scroll"] = True
            
        if "scroll-snap-type" in css_lower:
            behavior["snap_type"] = "detected"
            
        if "overflow: hidden" in css_lower or "overflow-x: hidden" in css_lower:
            behavior["hidden_overflow"] = True
            
        return behavior

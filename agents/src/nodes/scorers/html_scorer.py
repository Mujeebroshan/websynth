def score_html(html_code: str) -> float:
    # A simple scoring metric based on element count
    score = 0.0
    if not html_code:
        return score
    
    # Required elements
    if "<html" in html_code: score += 10.0
    if "<body" in html_code: score += 10.0
    if "<head" in html_code: score += 10.0
        
    # Structural
    if "<div" in html_code: score += 15.0
    if "<header" in html_code or "<nav" in html_code: score += 10.0
    if "<main" in html_code: score += 10.0
    if "<footer" in html_code: score += 5.0
        
    # Styling and attributes
    if "class=" in html_code: score += 15.0
    if "style=" in html_code: score -= 5.0 # Inline styles penalty
    if "<style>" not in html_code: score += 10.0 # External styles preferred
    
    # Simple length check to avoid empty body passing
    if len(html_code) > 200: score += 10.0
        
    return min(100.0, max(0.0, score))

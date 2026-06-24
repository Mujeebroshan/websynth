def score_html(html_code: str) -> float:
    # A simple scoring metric based on element count
    score = 50.0
    if "<div" in html_code:
        score += 10.0
    if "class=" in html_code:
        score += 10.0
    if "<style>" not in html_code:
        score += 10.0 # External styles preferred
    return min(100.0, score)

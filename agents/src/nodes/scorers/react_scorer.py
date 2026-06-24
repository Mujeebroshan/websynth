def score_react(react_code: str) -> float:
    # A simple scoring metric based on React conventions
    score = 50.0
    if "import React" in react_code:
        score += 10.0
    if "export default" in react_code:
        score += 10.0
    if "className=" in react_code:
        score += 10.0
    return min(100.0, score)

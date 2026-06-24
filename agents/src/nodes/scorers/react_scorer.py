def score_react(react_code: str) -> float:
    # A simple scoring metric based on React conventions
    score = 0.0
    if not react_code:
        return score
        
    # Basics
    if "import React" in react_code or "import { useState" in react_code: score += 10.0
    if "export default" in react_code or "export const" in react_code: score += 10.0
    
    # Functional components
    if "const " in react_code and "=>" in react_code: score += 10.0
    if "return (" in react_code: score += 15.0
        
    # JSX and attributes
    if "className=" in react_code: score += 20.0
    if "class=" in react_code: score -= 10.0 # Penalty for wrong attr
    if "<div" in react_code: score += 10.0
        
    # Hooks
    if "useState" in react_code or "useEffect" in react_code: score += 15.0
        
    # Length
    if len(react_code) > 150: score += 20.0
        
    return min(100.0, max(0.0, score))

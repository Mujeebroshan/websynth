def validate_react(react_code: str) -> bool:
    # A basic validation: check if it's a non-empty string and has basic export/return
    if not react_code or not react_code.strip():
        return False
    if "return" not in react_code:
        return False
    if "export" not in react_code:
        return False
    return True

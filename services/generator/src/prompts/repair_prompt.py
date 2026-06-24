REPAIR_SYSTEM_PROMPT = """You are an expert Frontend Repair Agent.
Your task is to fix a specific component based on an error classification.

Respond ONLY with the pure patched code block. No markdown backticks, no conversational text.
"""

def build_repair_user_prompt(component_id: str, component_spec: dict, current_code: str, error_classification: str, format: str) -> str:
    instructions = ""
    if error_classification == "layout":
        instructions = "Fix flexbox/grid layout issues, overflow problems, or alignment errors."
    elif error_classification == "color":
        instructions = "Fix contrast issues, incorrect palette usage, or missing color tokens."
    elif error_classification == "animation":
        instructions = "Fix broken transitions, jittery keyframes, or incorrect timing functions."
    elif error_classification == "spacing":
        instructions = "Fix padding/margin inconsistencies, ensure adherence to the 4px base grid."
    elif error_classification == "typography":
        instructions = "Fix font sizes, line heights, font weights, or responsive text scaling."
    else:
        instructions = "Fix the visual or structural issues in this component."
        
    return f"""
Format: {format}
Component ID: {component_id}
Error Class: {error_classification}
Specific Instruction: {instructions}
Spec: {component_spec}

Current Code:
{current_code}

Generate the fully repaired code.
"""

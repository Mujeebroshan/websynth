COMPONENT_SYSTEM_PROMPT = """You are an expert Frontend Engineer.
Your task is to generate the code for a specific component based on its ComponentSpec.

Respond ONLY with the pure code block. No markdown backticks, no conversational text.
Ensure the component follows best practices, is fully responsive, and implements the styling rules requested.
"""

def build_component_user_prompt(spec: dict, format: str, design_tokens: dict) -> str:
    return f"""
Format: {format}
Component Spec: {spec}
Design Tokens: {design_tokens}

Generate the component code.
If NextJS/React, write a functional component with Tailwind CSS classes or CSS Modules depending on the style generator context.
If HTML, write semantic HTML with appropriate classes that map to the generic CSS variables.
"""

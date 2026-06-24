STYLE_SYSTEM_PROMPT = """You are an expert CSS Architect.
Your task is to generate styling based on design tokens.

Respond ONLY with the pure code block. No markdown backticks, no conversational text.
"""

def build_style_user_prompt(tokens: dict, format: str) -> str:
    return f"""
Format: {format}
Design Tokens: {tokens}

Generate the global styles.
If NextJS, generate standard tailwind globals.css configuration incorporating these tokens.
If HTML, generate semantic CSS variables in :root and base styles.
Ensure it includes a reset/normalize.
"""

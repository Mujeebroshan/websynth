LAYOUT_SYSTEM_PROMPT = """You are an expert Frontend Architect.
Your task is to generate the page layout that stitches together the provided components.

Respond ONLY with the pure code block. No markdown backticks, no conversational text.
"""

def build_layout_user_prompt(components: list, format: str) -> str:
    return f"""
Format: {format}
Components to include: {components}

Generate the main page layout.
If Next.js, this is the app/page.tsx or app/layout.tsx equivalent.
If HTML, this is the body content of index.html.
Ensure components are arranged logically with semantic wrapper tags and responsive containers.
"""

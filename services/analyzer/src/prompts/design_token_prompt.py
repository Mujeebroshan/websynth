DESIGN_TOKEN_PROMPT = """
Extract primary, secondary, and accent colors, as well as typography and spacing scales.
You MUST return your response as a valid JSON object with the following structure:
{
  "colors": {
    "primary": "#hexcode",
    "secondary": "#hexcode",
    "accent": "#hexcode"
  },
  "typography": {
    "fontFamilies": ["Inter", "Roboto"],
    "fontSizes": ["12px", "16px"]
  },
  "spacing": ["4px", "8px", "16px"]
}
"""

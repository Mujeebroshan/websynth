COMPONENT_EXTRACTION_PROMPT = """
Extract all interactive and structural components from the provided image and HTML.
Map them to shadcn/ui equivalents where possible.
You MUST return your response as a valid JSON object with the following structure:
{
  "components": [
    {
      "name": "Button",
      "library": "shadcn/ui",
      "props": {"variant": "default"},
      "children": []
    }
  ]
}
"""

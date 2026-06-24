LAYOUT_ANALYSIS_PROMPT = """
Analyze the layout of this web page. 
Identify the macro-regions: Header, Hero, Main Content, Sidebar, Footer, etc.
You MUST return your response as a valid JSON object with the following structure:
{
  "regions": [
    {
      "name": "Header",
      "bounds": {"x": 0, "y": 0, "width": 1920, "height": 80},
      "components": ["Logo", "Navigation"]
    }
  ]
}
"""

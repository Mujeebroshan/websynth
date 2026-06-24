ANIMATION_ANALYSIS_PROMPT = """
Identify animations on the page. Classify them into Tier 1 (CSS), Tier 2 (Motion), or Tier 3 (GSAP).
You MUST return your response as a valid JSON object with the following structure:
{
  "animations": [
    {
      "selector": ".class-name",
      "type": "css|motion|gsap",
      "description": "description of the animation",
      "properties": {"duration": "0.3s", "easing": "ease-in-out"}
    }
  ]
}
"""

import pytest
from src.prompts.layout_analysis_prompt import LAYOUT_ANALYSIS_PROMPT

def test_prompts():
    assert "macro-regions" in LAYOUT_ANALYSIS_PROMPT

import pytest
from src.extractors.html_extractor import HtmlExtractor

def test_html_extractor():
    extractor = HtmlExtractor()
    assert extractor.extract("<html></html>") == "<html></html>"

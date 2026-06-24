import pytest
from src.models import PageData

def test_page_data_creation():
    data = PageData(url="http://example.com", title="Example")
    assert data.url == "http://example.com"
    assert data.title == "Example"

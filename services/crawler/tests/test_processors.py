import pytest
from src.processors.dom_compressor import DomCompressor

def test_dom_compressor():
    processor = DomCompressor()
    assert processor.compress({"node": "div"}) == {"node": "div"}

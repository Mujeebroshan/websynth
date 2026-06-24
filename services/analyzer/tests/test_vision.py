import pytest
from unittest.mock import patch, AsyncMock
from src.vision.gemini_vision import GeminiVisionClient

@pytest.mark.asyncio
async def test_vision_analysis():
    vision = GeminiVisionClient()
    with patch('src.vision.gemini_vision.litellm.acompletion') as mock_comp:
        mock_resp = AsyncMock()
        mock_resp.choices = [AsyncMock(message=AsyncMock(content="Found missing button"))]
        mock_comp.return_value = mock_resp
        
        result = await vision.analyze_screenshot("base64data")
        assert "missing button" in result

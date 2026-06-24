import pytest
from unittest.mock import patch, AsyncMock
# Using animation analyzer since pipeline is likely integrated there
from src.analyzers.animation_analyzer import AnimationAnalyzer

@pytest.mark.asyncio
async def test_animation_pipeline():
    analyzer = AnimationAnalyzer()
    with patch('src.clients.llm_client.LLMClient.generate_json') as mock_gen:
        mock_gen.return_value = {"animations": [{"selector": ".box", "type": "css", "trigger": "hover"}]}
        
        result = await analyzer.analyze({"css": ".box { transition: all 1s; }"})
        assert len(result) > 0
        assert result[0].selector == ".box"
        assert result[0].trigger == "hover"

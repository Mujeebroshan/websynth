import pytest
from unittest.mock import patch, AsyncMock
from src.analyzers.component_analyzer import ComponentAnalyzer

@pytest.mark.asyncio
async def test_component_analyzer():
    analyzer = ComponentAnalyzer()
    with patch('src.clients.llm_client.LLMClient.generate_json') as mock_gen:
        mock_gen.return_value = {"components": [{"name": "Button", "library": "shadcn/ui"}]}
        
        result = await analyzer.analyze({"html": "<button>Test</button>"})
        assert result.type == "Button"
        assert result.id == "root"

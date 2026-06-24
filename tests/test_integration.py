import pytest
from unittest.mock import patch, AsyncMock
from websynth.agents.src.nodes.crawl_poller_node import crawl_poller
from websynth.agents.src.state.pipeline_state import PipelineState

@pytest.mark.asyncio
async def test_crawl_poller_integration():
    state = PipelineState(
        job_id="test_job",
        url="http://example.com",
        project_id="test_proj",
        output_format="react",
        crawl_result_path="test_proj/crawl_result.json",
        errors=[],
        iterations=0,
        score=0.0,
        score_history=[],
        stage="crawl_polling"
    )
    
    with patch('websynth.agents.src.tools.minio_tool.MinioTool.object_exists') as mock_exists, \
         patch('websynth.agents.src.tools.minio_tool.MinioTool.read_json') as mock_read:
        
        mock_exists.return_value = True
        mock_read.return_value = {"screenshot_base64": "dummy_base64"}
        
        result = await crawl_poller(state)
        
        assert result["stage"] == "crawl_completed"
        assert result["original_screenshot"] == "dummy_base64"

import pytest
from unittest.mock import patch, AsyncMock
from src.crawlers.crawler_factory import get_crawler
from src.crawlers.static_crawler import StaticCrawler
from src.crawlers.playwright_crawler import PlaywrightCrawler

def test_get_crawler_static():
    crawler = get_crawler("http://example.com/article")
    assert isinstance(crawler, StaticCrawler)

def test_get_crawler_playwright():
    crawler = get_crawler("http://example.com/spa/app")
    assert isinstance(crawler, PlaywrightCrawler)

@pytest.mark.asyncio
async def test_static_crawler_process():
    crawler = StaticCrawler()
    with patch('httpx.AsyncClient.get') as mock_get:
        mock_response = AsyncMock()
        mock_response.status_code = 200
        mock_response.text = "<html><body><h1>Test</h1></body></html>"
        mock_get.return_value = mock_response
        
        result = await crawler.crawl("http://example.com", "test_proj")
        assert result.project_id == "test_proj"
        assert result.url == "http://example.com"
        assert "Test" in result.html

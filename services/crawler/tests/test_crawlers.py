import pytest
from src.crawlers.crawler_factory import get_crawler
from src.crawlers.static_crawler import StaticCrawler
from src.crawlers.playwright_crawler import PlaywrightCrawler

def test_get_crawler_static():
    crawler = get_crawler("http://example.com")
    assert isinstance(crawler, StaticCrawler)

def test_get_crawler_playwright():
    crawler = get_crawler("http://example.com/spa")
    assert isinstance(crawler, PlaywrightCrawler)

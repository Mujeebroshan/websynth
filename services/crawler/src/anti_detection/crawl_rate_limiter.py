import asyncio

class CrawlRateLimiter:
    async def wait(self, domain: str):
        # Basic sleep to prevent hitting rate limits
        await asyncio.sleep(1)

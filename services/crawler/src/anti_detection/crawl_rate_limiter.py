import asyncio
import random
import time

class CrawlRateLimiter:
    def __init__(self, base_delay: float = 2.0, jitter: float = 1.0):
        self.base_delay = base_delay
        self.jitter = jitter
        self.last_access_time = {}

    async def wait(self, domain: str):
        now = time.time()
        if domain in self.last_access_time:
            elapsed = now - self.last_access_time[domain]
            delay = self.base_delay + random.uniform(-self.jitter, self.jitter)
            if elapsed < delay:
                await asyncio.sleep(delay - elapsed)
        
        self.last_access_time[domain] = time.time()

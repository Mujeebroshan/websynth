import httpx
from typing import Optional, Dict, Any

class HttpTool:
    def __init__(self):
        # By default we can use an async client
        pass

    async def post(self, url: str, json: Dict[str, Any], timeout: int = 30) -> Optional[Dict[str, Any]]:
        async with httpx.AsyncClient(timeout=timeout) as client:
            try:
                response = await client.post(url, json=json)
                response.raise_for_status()
                return response.json()
            except Exception as e:
                print(f"HTTPTool POST error to {url}: {e}")
                return None

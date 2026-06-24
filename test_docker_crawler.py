import httpx
import asyncio
import sys
from websynth.agents.src.tools.minio_tool import MinioTool

async def test_crawler():
    payload = {
        "url": "https://shopify.com",
        "project_id": "test_docker_shopify"
    }
    
    async with httpx.AsyncClient(timeout=120.0) as client:
        try:
            print("Sending request to crawler...")
            response = await client.post("http://localhost:8001/crawl", json=payload)
            print(f"Status: {response.status_code}")
            
            try:
                data = response.json()
            except:
                print(response.text.encode('utf-8'))
                return
                
            print("Response:", str(data).encode('utf-8', errors='replace').decode('utf-8'))
            
            if data.get("status") == "success":
                path = data.get("result_path")
                print(f"Fetching {path} from Minio...")
                minio = MinioTool()
                result = minio.read_json(path)
                if result:
                    html = result.get("page_data", {}).get("html_content", "")
                    snippet = html[:500].encode('utf-8', errors='replace').decode('utf-8')
                    print(f"--- HTML CONTENT SNIPPET (len={len(html)}) ---")
                    print(snippet)
                    print("---------------------------------------------")
                else:
                    print("Failed to read from Minio")
        except Exception as e:
            print(f"Failed: {e}")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding='utf-8')
    asyncio.run(test_crawler())

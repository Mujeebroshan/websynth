import asyncio
import httpx

async def test_analyzer():
    print("Testing Analyzer Service...")
    
    url = "http://localhost:8002/analyze"
    # Provide a mock or basic crawl result that corresponds to what we got from stripe
    payload = {
        "project_id": "test_example",
        "crawl_result_path": "minio://websynth-assets/test_example/crawl_result.json"
    }
    
    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(url, json=payload)
            print(f"Status Code: {response.status_code}")
            if response.status_code == 200:
                data = response.json()
                print("Analyzer completed successfully!")
                print(f"Result Path: {data.get('result_path')}")
            else:
                print(f"Analyzer Error: {response.text}")
    except Exception as e:
        print(f"Exception connecting to Analyzer: {e}")

if __name__ == "__main__":
    asyncio.run(test_analyzer())

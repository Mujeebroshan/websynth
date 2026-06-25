import asyncio
import httpx
import json

async def test_generator():
    """Test the generator service directly with a mock analysis result."""
    print("=== Generator Service Test ===\n")
    
    # 1. Health check
    async with httpx.AsyncClient(timeout=30) as client:
        r = await client.get("http://localhost:8003/health")
        print(f"Health: {r.json()}")
    
    # 2. Test partial generate (repair endpoint)
    print("\n--- Testing /generate/partial ---")
    payload = {
        "project_id": "test_gen",
        "code": '<div class="header"><h1>Hello</h1></div>',
        "errors": [
            {"type": "classification", "category": "styling", "message": "Missing responsive layout"},
            {"message": "No semantic HTML tags used"}
        ],
        "framework": "html"
    }
    
    try:
        async with httpx.AsyncClient(timeout=120) as client:
            r = await client.post("http://localhost:8003/generate/partial", json=payload)
            print(f"Status: {r.status_code}")
            if r.status_code == 200:
                data = r.json()
                has_patched = "patched_code" in data
                patched_len = len(data.get("patched_code", ""))
                print(f"Response has 'patched_code': {has_patched}")
                print(f"Patched code length: {patched_len}")
                if patched_len > 0:
                    print(f"First 200 chars: {data['patched_code'][:200]}")
                    print("✅ PASS: /generate/partial returns patched_code")
                else:
                    print("❌ FAIL: patched_code is empty")
            else:
                print(f"Error: {r.text[:500]}")
                print("❌ FAIL: /generate/partial returned error")
    except Exception as e:
        print(f"Exception: {e}")
        print("❌ FAIL: Could not reach generator")

if __name__ == '__main__':
    asyncio.run(test_generator())

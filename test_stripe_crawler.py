import httpx
import asyncio
import json

async def test_stripe():
    print("\n--- Testing https://stripe.com ---")
    async with httpx.AsyncClient(timeout=120) as client:
        resp = await client.post("http://localhost:8001/crawl", json={"url": "https://stripe.com", "project_id": "test_stripe_v2"})
        print(f"Status: {resp.status_code}")
        if resp.status_code != 200:
            print(resp.text)
            return
            
        data = resp.json()
        result_path = data.get("result_path")
        print(f"Result Path: {result_path}")
        
        from minio import Minio
        mc = Minio("localhost:9000", access_key="admin", secret_key="admin123", secure=False)
        try:
            resp_minio = mc.get_object("websynth-assets", "test_stripe_v2/crawl_result.json")
            crawl_result = json.loads(resp_minio.read().decode("utf-8"))
        except Exception as e:
            print(f"Failed to read from MinIO: {e}")
            return
        page_data = crawl_result.get("page_data", {})
        assets = crawl_result.get("assets", {})
        
        print(f"HTML present: {bool(page_data.get('html_content'))} (length: {len(page_data.get('html_content', ''))})")
        print(f"screenshot_path: {page_data.get('screenshot_path')}")
        print(f"screenshot_base64 present: {bool(crawl_result.get('screenshot_base64'))}")
        
        print(f"assets.images count: {len(assets.get('images', []))}")
        print(f"assets.css_files count: {len(assets.get('css_files', []))}")
        print(f"assets.js_files count: {len(assets.get('js_files', []))}")
        print(f"assets.videos count: {len(assets.get('videos', []))}")
        print(f"assets.video_posters count: {len(assets.get('video_posters', []))}")
        print(f"assets.embeds count: {len(assets.get('embeds', []))}")
        
        # Check top-level fields
        print(f"\ncss_variables count: {len(crawl_result.get('css_variables', {}))}")
        print(f"detected_animations count: {len(crawl_result.get('detected_animations', []))}")
        print(f"detected_libraries count: {len(crawl_result.get('detected_libraries', []))}")
        print(f"breakpoints count: {len(crawl_result.get('breakpoints', []))}")
        
        # Verification summary
        print("\n=== VERIFICATION ===")
        checks = {
            "HTML > 100 chars": len(page_data.get('html_content', '')) > 100,
            "assets.images > 0": len(assets.get('images', [])) > 0,
            "assets.css_files > 0": len(assets.get('css_files', [])) > 0,
            "assets.js_files > 0": len(assets.get('js_files', [])) > 0,
            "screenshot present": bool(page_data.get('screenshot_path') or crawl_result.get('screenshot_base64')),
        }
        for check, result in checks.items():
            status = "✅ PASS" if result else "❌ FAIL"
            print(f"  {status}: {check}")

if __name__ == '__main__':
    asyncio.run(test_stripe())

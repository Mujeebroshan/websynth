import httpx
import asyncio
import json

async def test_url(url, project_id):
    print(f"\n--- Testing {url} ---")
    async with httpx.AsyncClient(timeout=120) as client:
        resp = await client.post("http://localhost:8001/crawl", json={"url": url, "project_id": project_id})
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
            resp_minio = mc.get_object("websynth-assets", f"{project_id}/crawl_result.json")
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

async def main():
    await test_url("https://example.com", "test_example")

if __name__ == '__main__':
    asyncio.run(main())

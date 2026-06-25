"""
WebSynth E2E Vertical Slice Test
Tests: Crawler -> Analyzer -> Generator pipeline
Uses only ASCII output (no emoji) for Windows compatibility.
"""
import asyncio
import httpx
import json
import sys

async def e2e_test():
    results = []
    
    def check(name, condition, detail=""):
        status = "PASS" if condition else "FAIL"
        results.append((name, condition))
        msg = f"  [{status}] {name}"
        if detail:
            msg += f" -- {detail}"
        print(msg)
    
    print("=" * 60)
    print("WebSynth E2E Vertical Slice Test")
    print("=" * 60)
    
    # Phase 1: Health Checks
    print("\n--- Phase 1: Service Health Checks ---")
    services = {
        "Crawler": "http://localhost:8001/health",
        "Analyzer": "http://localhost:8002/health",
        "Generator": "http://localhost:8003/health",
    }
    
    async with httpx.AsyncClient(timeout=10) as client:
        for name, url in services.items():
            try:
                r = await client.get(url)
                check(f"{name} /health", r.status_code == 200, f"status={r.status_code}")
            except Exception as e:
                check(f"{name} /health", False, str(e))
    
    # Phase 2: Crawler
    print("\n--- Phase 2: Crawler (example.com) ---")
    crawl_ok = False
    async with httpx.AsyncClient(timeout=120) as client:
        try:
            r = await client.post("http://localhost:8001/crawl", json={"url": "https://example.com", "project_id": "e2e_test"})
            check("Crawler returns 200", r.status_code == 200)
            if r.status_code == 200:
                data = r.json()
                check("Crawler returns result_path", "result_path" in data, data.get("result_path", ""))
                crawl_ok = True
        except Exception as e:
            check("Crawler POST /crawl", False, str(e))
    
    if crawl_ok:
        from minio import Minio
        mc = Minio("localhost:9000", access_key="admin", secret_key="admin123", secure=False)
        try:
            resp = mc.get_object("websynth-assets", "e2e_test/crawl_result.json")
            crawl_result = json.loads(resp.read().decode("utf-8"))
            pd = crawl_result.get("page_data", {})
            assets = crawl_result.get("assets", {})
            
            html_len = len(pd.get("html_content", ""))
            check("HTML > 100 chars", html_len > 100, f"length={html_len}")
            check("CrawlResult has page_data", bool(pd))
            check("CrawlResult has assets", bool(assets))
            check("Assets has images field", "images" in assets)
            check("Assets has css_files field", "css_files" in assets)
            check("Assets has js_files field", "js_files" in assets)
            check("Assets has videos field", "videos" in assets)
            check("Assets has embeds field", "embeds" in assets)
        except Exception as e:
            check("Read CrawlResult from MinIO", False, str(e))
    
    # Phase 3: Analyzer
    print("\n--- Phase 3: Analyzer ---")
    analyze_ok = False
    async with httpx.AsyncClient(timeout=120) as client:
        try:
            payload = {
                "project_id": "e2e_test",
                "crawl_result_path": "minio://websynth-assets/e2e_test/crawl_result.json"
            }
            r = await client.post("http://localhost:8002/analyze", json=payload)
            check("Analyzer returns 200", r.status_code == 200, f"status={r.status_code}")
            if r.status_code == 200:
                data = r.json()
                check("Analyzer returns result_path", "result_path" in data, data.get("result_path", ""))
                analyze_ok = True
        except Exception as e:
            check("Analyzer POST /analyze", False, str(e))
    
    if analyze_ok:
        try:
            resp = mc.get_object("websynth-assets", "e2e_test/analysis_result.json")
            analysis = json.loads(resp.read().decode("utf-8"))
            
            check("AnalysisResult has component_tree", "component_tree" in analysis)
            check("AnalysisResult has design_tokens", "design_tokens" in analysis)
            
            dt = analysis.get("design_tokens", {})
            check("Design tokens has colors", len(dt.get("colors", {})) > 0, f"count={len(dt.get('colors', {}))}")
            check("Design tokens has typography", len(dt.get("typography", {})) > 0)
            
            check("Has animation_inventory", "animation_inventory" in analysis,
                  f"count={len(analysis.get('animation_inventory', []))}")
            check("Has interaction_map", "interaction_map" in analysis,
                  f"count={len(analysis.get('interaction_map', []))}")
        except Exception as e:
            check("Read AnalysisResult from MinIO", False, str(e))
    
    # Phase 4: Generator (partial repair)
    print("\n--- Phase 4: Generator (/generate/partial) ---")
    async with httpx.AsyncClient(timeout=120) as client:
        try:
            payload = {
                "project_id": "e2e_test",
                "code": "<div><h1>Test</h1></div>",
                "errors": [{"message": "Missing semantic HTML"}],
                "framework": "html"
            }
            r = await client.post("http://localhost:8003/generate/partial", json=payload)
            check("Generator partial returns 200", r.status_code == 200, f"status={r.status_code}")
            if r.status_code == 200:
                data = r.json()
                check("Response has patched_code key", "patched_code" in data)
                check("patched_code is non-empty", len(data.get("patched_code", "")) > 0,
                      f"length={len(data.get('patched_code', ''))}")
        except Exception as e:
            check("Generator /generate/partial", False, str(e))
    
    # Summary
    print("\n" + "=" * 60)
    passed = sum(1 for _, ok in results if ok)
    failed = sum(1 for _, ok in results if not ok)
    total = len(results)
    print(f"Results: {passed}/{total} passed, {failed} failed")
    print("=" * 60)
    
    if failed > 0:
        print("\nFailed checks:")
        for name, ok in results:
            if not ok:
                print(f"  - {name}")
    
    return failed == 0

if __name__ == "__main__":
    success = asyncio.run(e2e_test())
    sys.exit(0 if success else 1)

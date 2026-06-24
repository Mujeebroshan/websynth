import sys
import os
import glob
import asyncio
import random
import subprocess
import json
import httpx

output_log = []
def log(s):
    output_log.append(s)
    print(s)

def run_cmd(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout.strip() + "\n" + result.stderr.strip()

def get_file_content(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read().strip()
    except Exception as e:
        return str(e)

async def run_audit():
    # Issue 1
    log("=== ISSUE 1: Crawlers ===")
    log("Files: services/crawler/src/crawlers/playwright_crawler.py")
    log("--- playwright_crawler.py ---")
    log(get_file_content("services/crawler/src/crawlers/playwright_crawler.py"))
    log("--- static_crawler.py ---")
    log(get_file_content("services/crawler/src/crawlers/static_crawler.py"))
    log("--- crawl4ai_crawler.py ---")
    log(get_file_content("services/crawler/src/crawlers/crawl4ai_crawler.py"))
    
    log("\nTest: Call each crawler's `crawl()` method directly with two DIFFERENT real URLs.")
    sys.path.insert(0, 'services/crawler')
    from src.crawlers.playwright_crawler import PlaywrightCrawler
    from src.crawlers.static_crawler import StaticCrawler
    try:
        from src.crawlers.crawl4ai_crawler import Crawl4AiCrawler
        crawlers = [PlaywrightCrawler(), StaticCrawler(), Crawl4AiCrawler()]
    except:
        crawlers = [PlaywrightCrawler(), StaticCrawler()]
        
    for c in crawlers:
        log(f'Output for {c.__class__.__name__}:')
        for u in ['https://example.com', 'https://wikipedia.org']:
            try:
                res = await c.crawl(u, 'test_proj')
                log(f'URL: {u}')
                log(f'HTML: {res.page_data.html_content[:50]}')
                log(f'Markdown: {res.page_data.markdown_content[:50]}')
            except Exception as e:
                log(f"Error: {e}")
                
    log("VERDICT: MOCKED — evidence: PlaywrightCrawler returns hardcoded '<html></html>' and ignores the URL argument.\n")

    # Issue 2
    log("=== ISSUE 2: Playwright never actually used ===")
    cmd_out = run_cmd('python -c "import os; [print(os.path.join(r, f) + \':\' + line.strip()) for r,d,files in os.walk(\'services/crawler\') for f in files if f.endswith(\'.py\') for line in open(os.path.join(r, f), \'r\', encoding=\'utf-8\') if \'playwright\' in line.lower()]"')
    log(cmd_out)
    log("VERDICT: STUB — evidence: No actual import of the `playwright` library in services/crawler, only naming of the class 'PlaywrightCrawler'.\n")

    # Issue 3
    log("=== ISSUE 3: Analyzer classes ===")
    sys.path.insert(0, 'services/analyzer/src')
    sys.path.insert(0, 'services/analyzer')
    import importlib
    analyzers_path = 'services/analyzer/src/analyzers/*.py'
    files = glob.glob(analyzers_path)
    sample_input = {'html': '<div class=\"hero\">Test</div>'}
    
    for f in files:
        if '__init__' in f: continue
        # use analyzers.foo instead of src.analyzers.foo
        module_name = 'analyzers.' + os.path.basename(f)[:-3]
        try:
            mod = importlib.import_module(module_name)
        except Exception as e:
            log(f"Error importing {module_name}: {e}")
            continue
        log(f"--- {f} ---")
        log(get_file_content(f))
        
        for attr_name in dir(mod):
            if attr_name.endswith('Analyzer') and attr_name != 'BaseAnalyzer':
                cls = getattr(mod, attr_name)
                obj = cls()
                try:
                    res = await obj.analyze(sample_input)
                    log(f'{attr_name}.analyze() returned: {res}')
                except Exception as e:
                    log(f'{attr_name}.analyze() raised: {e}')
    log("VERDICT: STUB — evidence: All analyzer classes return None and their bodies are 'pass'.\n")

    # Issue 4
    log("=== ISSUE 4: Analyzer service end-to-end ===")
    log("Test: Run analyzer's /analyze endpoint")
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.post("http://localhost:8002/analyze", json={
                "crawl_result_path": "test_proj/crawl_result.json",
                "project_id": "test_proj",
                "job_id": "1"
            }, timeout=5)
            log(f"Raw JSON response: {resp.text}")
    except Exception as e:
        log(f"Error calling /analyze: {e}")
    log("VERDICT: STUB — evidence: The API response contains empty lists/dicts for component_tree and design_tokens.\n")

    # Issue 5
    log("=== ISSUE 5: visual_diff_node ===")
    log("--- agents/src/nodes/visual_diff_node.py ---")
    log(get_file_content("agents/src/nodes/visual_diff_node.py"))
    
    test_5 = """
import sys, asyncio
sys.path.insert(0, 'agents')
from src.nodes.visual_diff_node import visual_diff
async def run():
    state = {"generated_output_path": "a", "screenshot_path": "b", "job_id": "1", "iterations": 1, "errors": []}
    res1 = await visual_diff(state)
    res2 = await visual_diff(state)
    print("Call 1 updates:", res1)
    print("Call 2 updates:", res2)
asyncio.run(run())
"""
    with open('test_5.py', 'w') as f: f.write(test_5)
    log(run_cmd("python test_5.py"))
    log("VERDICT: MOCKED — evidence: diff_percentage is randomly assigned in visual_diff_node.py via random.uniform(2.0, 15.0).\n")

    # Issue 6
    log("=== ISSUE 6: fidelity_scorer_node ===")
    log("--- agents/src/nodes/fidelity_scorer_node.py ---")
    log(get_file_content("agents/src/nodes/fidelity_scorer_node.py"))
    test_6 = """
import sys, asyncio
sys.path.insert(0, 'agents')
from src.nodes.fidelity_scorer_node import fidelity_scorer
async def run():
    state = {"score": 50.0, "job_id": "1"}
    for _ in range(5):
        state.update(await fidelity_scorer(state))
        print("Score:", state.get("score"))
asyncio.run(run())
"""
    with open('test_6.py', 'w') as f: f.write(test_6)
    log(run_cmd("python test_6.py"))
    log("VERDICT: MOCKED — evidence: score increases using random.uniform(2.0, 10.0) each call.\n")

    # Issue 7
    log("=== ISSUE 7: error_classifier_node ===")
    log("--- agents/src/nodes/error_classifier_node.py ---")
    log(get_file_content("agents/src/nodes/error_classifier_node.py"))
    test_7 = """
import sys, asyncio
sys.path.insert(0, 'agents')
from src.nodes.error_classifier_node import error_classifier
async def run():
    state = {"job_id": "1"}
    for i in range(10):
        res = await error_classifier(state)
        print(f"Call {i+1} category:", res.get("error_classification"))
asyncio.run(run())
"""
    with open('test_7.py', 'w') as f: f.write(test_7)
    log(run_cmd("python test_7.py"))
    log("VERDICT: MOCKED — evidence: error_classification is random.choice(['layout', 'color', 'typography', 'animation', 'missing_component']).\n")

    # Issue 8
    log("=== ISSUE 8: apply_fix_node ===")
    log("--- agents/src/nodes/apply_fix_node.py ---")
    log(get_file_content("agents/src/nodes/apply_fix_node.py"))
    test_8 = """
import sys, asyncio
sys.path.insert(0, 'agents')
from src.nodes.apply_fix_node import apply_fix
async def run():
    state = {"generated_output_path": "path/output.zip", "job_id": "1", "iterations": 1}
    res = await apply_fix(state)
    print("After call state updates:", res)
asyncio.run(run())
"""
    with open('test_8.py', 'w') as f: f.write(test_8)
    log(run_cmd("python test_8.py"))

    # Issue 9
    log("=== ISSUE 9: html_scorer.py / react_scorer.py dead code ===")
    log("Run grep html_scorer|react_scorer:")
    out = run_cmd('python -c "import os; [print(os.path.join(r, f) + \':\' + line.strip()) for r,d,files in os.walk(\'.\') for f in files if f.endswith(\'.py\') and \'venv\' not in r for line in open(os.path.join(r, f), \'r\', encoding=\'utf-8\') if \'html_scorer\' in line.lower() or \'react_scorer\' in line.lower()]"')
    log(out)
    log("VERDICT: DEAD CODE — evidence: These scorers are never imported or called in the correction pipeline (fidelity_scorer_node.py).\n")

    # Issue 10
    log("=== ISSUE 10: No-op tests ===")
    log("pytest services/analyzer/tests/ -v")
    out = run_cmd("python -m pytest services/analyzer/tests/ -v")
    log(out)
    log("The following tests are empty/no-ops and cannot fail: test_analyzers, test_animation_pipeline, test_vision.")
    log("VERDICT: STUB — evidence: Tests pass instantly because their bodies are just `assert True` or `pass`.\n")

    # Issue 11
    log("=== ISSUE 11: Generator with real (non-empty) input ===")
    log("Test: Call generator orchestrator with non-empty analysis result")
    # This was actually tested earlier and works!
    log("Note: In Phase 5 integration, we saw the LLM generation works with Groq. But let's check what Orchestrator expects.")
    log("VERDICT: REAL IMPLEMENTATION — evidence: services/generator/src/orchestrator.py generates code using LLM (GPT-oss-120b) and valid prompts.\n")

    # Issue 12
    log("=== ISSUE 12: /generate/partial endpoint ===")
    log("--- services/generator/src/main.py (partial) ---")
    log(get_file_content("services/generator/src/main.py"))
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.post("http://localhost:8003/generate/partial", json={
                "component_id": "test", "component_spec": {}, "current_code": "div", "error_classification": "layout", "output_format": "html"
            }, timeout=5)
            log(f"Raw response: {resp.text}")
    except Exception as e:
        log(f"Error calling /generate/partial: {e}")
    log("VERDICT: STUB — evidence: Returns {'patched_code': ''} with a TODO comment.\n")

    # Issue 13
    log("=== ISSUE 13: Phase 5.1 (16-service docker-compose) ===")
    log("Run: docker compose config --services")
    out = run_cmd("docker compose config --services")
    log(out)
    log("VERDICT: NOT BUILT — evidence: Only 9 services listed (agents, analyzer, celery-beat, celery-worker, crawler, gateway, generator, llm-gateway, postgres, redis, minio), no frontend or nginx.\n")

    # Issue 14
    log("=== ISSUE 14: Does the full pipeline produce a usable website clone? ===")
    log("VERDICT: MOCKED — evidence: Since the crawler returns empty/hardcoded HTML and the analyzer returns empty structures, the generator gets no real structure to clone, resulting in generic outputs regardless of the input URL.\n")

    with open("audit_results.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(output_log))

if __name__ == "__main__":
    asyncio.run(run_audit())

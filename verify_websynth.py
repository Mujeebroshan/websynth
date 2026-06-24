#!/usr/bin/env python3
"""
WebSynth Audit Verification Script
Verifies all 14 issues from the codebase audit report.
Run from your websynth project root:
    python verify_websynth.py
"""

import subprocess
import sys
import json
import time
import os
import re

import sys
sys.stdout.reconfigure(encoding='utf-8')

# ── colour helpers ────────────────────────────────────────────────────────────
GREEN  = "\033[92m"
RED    = "\033[91m"
YELLOW = "\033[93m"
BLUE   = "\033[94m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

def ok(msg):    print(f"  {GREEN}✓ PASS{RESET}  {msg}")
def fail(msg):  print(f"  {RED}✗ FAIL{RESET}  {msg}")
def warn(msg):  print(f"  {YELLOW}⚠ WARN{RESET}  {msg}")
def info(msg):  print(f"  {BLUE}ℹ INFO{RESET}  {msg}")
def header(msg):print(f"\n{BOLD}{BLUE}{'-'*60}{RESET}\n{BOLD} {msg}{RESET}\n{'-'*60}")

results = []   # (issue_num, label, passed: bool)

def record(num, label, passed):
    results.append((num, label, passed))
    (ok if passed else fail)(label)

# ── shell helpers ─────────────────────────────────────────────────────────────
def run(cmd, capture=True, timeout=30):
    """Run a shell command, return (stdout, stderr, returncode)."""
    try:
        r = subprocess.run(
            cmd, shell=True, capture_output=capture,
            text=True, timeout=timeout
        )
        return r.stdout, r.stderr, r.returncode
    except subprocess.TimeoutExpired:
        return "", "TIMEOUT", 1
    except Exception as e:
        return "", str(e), 1

def grep(pattern, path, recursive=True):
    hits = []
    # convert basic sed/grep or escaped pipes to python |
    py_pattern = pattern.replace(r'\|', '|')
    regex = re.compile(py_pattern)
    
    if os.path.isfile(path):
        files = [path]
    else:
        files = []
        for root, dirs, filenames in os.walk(path):
            if "__pycache__" in root: continue
            for f in filenames:
                if f.endswith(".py") or f.endswith(".html") or f.endswith(".json"):
                    files.append(os.path.join(root, f))
            if not recursive:
                break
    
    for file in files:
        try:
            with open(file, 'r', encoding='utf-8') as f:
                if regex.search(f.read()):
                    hits.append(file)
        except Exception:
            pass
    return "\n".join(hits)

def grep_count(pattern, path):
    count = 0
    py_pattern = pattern.replace(r'\|', '|')
    regex = re.compile(py_pattern, re.MULTILINE)
    
    files = []
    if os.path.isfile(path):
        files = [path]
    else:
        for root, dirs, filenames in os.walk(path):
            if "__pycache__" in root: continue
            for f in filenames:
                if f.endswith(".py"):
                    files.append(os.path.join(root, f))
                    
    for file in files:
        try:
            with open(file, 'r', encoding='utf-8') as f:
                content = f.read()
                # For count, we want non-overlapping matches
                matches = regex.findall(content)
                count += len(matches)
        except Exception:
            pass
    return count

def docker_exec(service, cmd, timeout=60):
    return run(f'docker compose exec -T {service} {cmd}', timeout=timeout)

import urllib.request
import urllib.error
def curl_post(url, data, timeout=30):
    payload = json.dumps(data).encode('utf-8')
    req = urllib.request.Request(url, data=payload, headers={'Content-Type': 'application/json'}, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=timeout) as f:
            return f.read().decode('utf-8'), "", f.getcode()
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode('utf-8')
        except:
            body = ""
        return body, "", e.code
    except Exception as e:
        return str(e), str(e), 0


# ══════════════════════════════════════════════════════════════════════════════
#  ISSUE 1 & 2 — Real crawlers + Playwright actually imported
# ══════════════════════════════════════════════════════════════════════════════
header("ISSUE 1 & 2 — Crawlers: real implementation + Playwright import")

# 1a. playwright library imported (not just named)
hits = grep("from playwright", "services/crawler/src")
record(1, "playwright.async_api imported in crawler source", bool(hits))

# 1b. StaticCrawler doesn't return hardcoded HTML
out = grep(r"html>Static</html>|<html></html>", "services/crawler/src/crawlers/")
record(1, "No hardcoded <html></html> stub in crawlers", not bool(out.strip()))

# 1c. httpx or requests used in static_crawler
hits = grep(r"httpx\|requests", "services/crawler/src/crawlers/static_crawler.py", recursive=False)
record(1, "StaticCrawler uses real HTTP client (httpx/requests)", bool(hits))

# 1d. Live crawl test inside Docker
info("Running live crawl test inside crawler container (may take 30 s)...")
test_script = (
    "python -c \""
    "import asyncio, sys; sys.path.insert(0,'app');"
    "from src.crawlers.static_crawler import StaticCrawler;"
    "async def t():"
    "  r=await StaticCrawler().crawl('https://example.com','verify');"
    "  print(len(r.page_data.html_content));"
    "asyncio.run(t())\""
)
stdout, stderr, rc = docker_exec("crawler", test_script, timeout=45)
try:
    lines = stdout.strip().splitlines()
    html_len = int(next(line for line in reversed(lines) if line.isdigit()))
    record(2, f"Live StaticCrawler returned {html_len} chars of HTML (need >500)", html_len > 500)
except Exception:
    record(2, "Live StaticCrawler test failed to run", False)
    warn(f"stdout: {stdout[-200:]}")


# ══════════════════════════════════════════════════════════════════════════════
#  ISSUE 3 — Analyzer classes not all `pass`
# ══════════════════════════════════════════════════════════════════════════════
header("ISSUE 3 — Analyzer classes: real implementation")

analyzer_dir = "services/analyzer/src/analyzers"
pass_count = grep_count(r"def analyze.*:\s*\n\s*pass", analyzer_dir)
record(3, "No analyzer class bodies are bare `pass`", pass_count == 0)

gemini_hits = grep(r"GeminiVisionClient\|LLMClient\|litellm\|openai", analyzer_dir)
record(3, "Analyzers reference real LLM client", bool(gemini_hits))

pydantic_hits = grep(r"AnalysisResult\|BaseModel", analyzer_dir)
record(3, "Analyzers return typed Pydantic models", bool(pydantic_hits))


# ══════════════════════════════════════════════════════════════════════════════
#  ISSUE 4 — Analyzer end-to-end API
# ══════════════════════════════════════════════════════════════════════════════
header("ISSUE 4 — Analyzer service end-to-end")

body, http_code, _ = curl_post(
    "http://localhost:8002/analyze",
    {"crawl_result_path": "minio://verify/crawl_result.json",
     "project_id": "verify", "job_id": "audit_check"}
)
not_empty = (
    '"component_tree":[]' not in body and
    '"design_tokens":{}' not in body and
    '"detail"' not in body
)
record(4, f"POST /analyze returns non-empty structure (HTTP {http_code})", not_empty)
if not not_empty:
    info(f"Response snippet: {body[:300]}")


# ══════════════════════════════════════════════════════════════════════════════
#  ISSUE 5 — visual_diff_node: no random
# ══════════════════════════════════════════════════════════════════════════════
header("ISSUE 5 — visual_diff_node: random removed")

vd_file = "agents/src/nodes/visual_diff_node.py"
out = grep("random", vd_file)
record(5, "random.uniform removed from visual_diff_node.py", not bool(out.strip()))

vision_hit = grep(r"VisionTool\|compare_images", vd_file, recursive=False)
record(5, "VisionTool.compare_images called in visual_diff_node", bool(vision_hit))


# ══════════════════════════════════════════════════════════════════════════════
#  ISSUE 6 — fidelity_scorer_node: no random, real scorers
# ══════════════════════════════════════════════════════════════════════════════
header("ISSUE 6 — fidelity_scorer_node: random removed, real scorers used")

fs_file = "agents/src/nodes/fidelity_scorer_node.py"
out = grep("random", fs_file)
record(6, "random.uniform removed from fidelity_scorer_node.py", not bool(out.strip()))

scorer_hit = grep(r"html_scorer\|react_scorer", fs_file, recursive=False)
record(6, "html_scorer / react_scorer imported in fidelity_scorer_node", bool(scorer_hit))


# ══════════════════════════════════════════════════════════════════════════════
#  ISSUE 7 — error_classifier_node: no random
# ══════════════════════════════════════════════════════════════════════════════
header("ISSUE 7 — error_classifier_node: random removed")

ec_file = "agents/src/nodes/error_classifier_node.py"
out = grep("random", ec_file)
record(7, "random.choice removed from error_classifier_node.py", not bool(out.strip()))

llm_hit = grep(r"litellm\|openai\|LLMClient", ec_file, recursive=False)
record(7, "LLM client used in error_classifier_node", bool(llm_hit))


# ══════════════════════════════════════════════════════════════════════════════
#  ISSUE 8 — apply_fix_node: real HTTP call to /generate/partial
# ══════════════════════════════════════════════════════════════════════════════
header("ISSUE 8 — apply_fix_node: real HTTP call")

af_file = "agents/src/nodes/apply_fix_node.py"
httpx_hit = grep(r"httpx\|requests", af_file, recursive=False)
record(8, "apply_fix_node makes real HTTP call (httpx/requests)", bool(httpx_hit))

partial_hit = grep("generate/partial", af_file, recursive=False)
record(8, "apply_fix_node calls /generate/partial endpoint", bool(partial_hit))


# ══════════════════════════════════════════════════════════════════════════════
#  ISSUE 9 — html_scorer / react_scorer not dead code
# ══════════════════════════════════════════════════════════════════════════════
header("ISSUE 9 — html_scorer / react_scorer: no longer dead code")

for scorer in ("html_scorer", "react_scorer"):
    hits = grep(scorer, "agents/src")
    record(9, f"{scorer} imported somewhere in agents/src", bool(hits))


# ══════════════════════════════════════════════════════════════════════════════
#  ISSUE 10 — Tests are not no-ops
# ══════════════════════════════════════════════════════════════════════════════
header("ISSUE 10 — Tests: no bare assert True / pass stubs")

noop_count = grep_count(r"assert True\b", "services/analyzer/tests/")
record(10, "No bare `assert True` in analyzer tests", noop_count == 0)

noop_count2 = grep_count(r"^\s*pass\s*$", "services/analyzer/tests/")
record(10, "No bare `pass` bodies in analyzer tests", noop_count2 == 0)


# ══════════════════════════════════════════════════════════════════════════════
#  ISSUE 11 — Generator produces real output
# ══════════════════════════════════════════════════════════════════════════════
header("ISSUE 11 — Generator: real LLM-driven output")

orch = "services/generator/src/orchestrator.py"
llm_hit = grep(r"litellm\|openai\|groq\|LLM\|llm", orch, recursive=False)
record(11, "orchestrator.py calls a real LLM", bool(llm_hit))

zip_hit = grep(r"zipfile\|ZipFile\|minio\|MinIO", orch, recursive=False)
record(11, "orchestrator.py writes output to storage (zip/MinIO)", bool(zip_hit))


# ══════════════════════════════════════════════════════════════════════════════
#  ISSUE 12 — /generate/partial endpoint not empty
# ══════════════════════════════════════════════════════════════════════════════
header("ISSUE 12 — /generate/partial: real implementation")

body, http_code, _ = curl_post(
    "http://localhost:8003/generate/partial",
    {"component_id": "btn",
     "component_spec": {"type": "button"},
     "current_code": "<div class='btn'>Click</div>",
     "error_classification": "layout",
     "output_format": "html"}
)
stub_response = '"patched_code": ""' in body or body.strip() == '{"patched_code":""}'
record(12, f"POST /generate/partial returns non-empty patched_code (HTTP {http_code})",
       not stub_response and '"patched_code"' in body)
if stub_response:
    warn("Still returning empty patched_code stub!")


# ══════════════════════════════════════════════════════════════════════════════
#  ISSUE 13 — Docker services
# ══════════════════════════════════════════════════════════════════════════════
header("ISSUE 13 — Docker: expected services present")

out, _, _ = run("docker compose config --services")
services = set(out.strip().splitlines())
expected = {"minio","llm-gateway","agents","analyzer","crawler","generator",
            "postgres","redis","gateway"}
missing = expected - services
record(13, f"All 9 core services present ({', '.join(sorted(missing)) or 'none missing'})",
       len(missing) == 0)

# check all are running
out2, _, _ = run("docker compose ps")
running_issues = []
for svc in expected:
    if svc not in out2:
        running_issues.append(svc)
record(13, f"All core services appear in `docker compose ps`",
       len(running_issues) == 0)


# ══════════════════════════════════════════════════════════════════════════════
#  ISSUE 14 — End-to-end: two different URLs produce different output
# ══════════════════════════════════════════════════════════════════════════════
header("ISSUE 14 — End-to-end: different URLs → different HTML output")

info("Triggering two crawls (example.com vs wikipedia.org). This may take 60 s…")

def trigger_crawl(url, project_id):
    body, code, _ = curl_post(
        "http://localhost:8001/crawl",
        {"url": url, "project_id": project_id},
        timeout=90
    )
    return body, code

body1, code1 = trigger_crawl("https://example.com",   "audit_url1")
body2, code2 = trigger_crawl("https://wikipedia.org",  "audit_url2")

# Simple divergence check on raw response bodies
same = (body1.strip() == body2.strip())
both_non_empty = len(body1) > 50 and len(body2) > 50

record(14, "Both crawl responses are non-empty", both_non_empty)
record(14, "Two different URLs produce different crawl responses", not same)

if same:
    warn("Both URLs returned identical output — crawler is likely still mocked.")


# ══════════════════════════════════════════════════════════════════════════════
#  SUMMARY
# ══════════════════════════════════════════════════════════════════════════════
header("VERIFICATION SUMMARY")

passed = sum(1 for _, _, p in results if p)
total  = len(results)
pct    = int(100 * passed / total) if total else 0

print(f"\n  Total checks : {total}")
print(f"  {GREEN}Passed{RESET}        : {passed}")
print(f"  {RED}Failed{RESET}        : {total - passed}")
print(f"  Score         : {pct}%\n")

print(f"{'Issue':<8} {'Check':<52} {'Result'}")
print("─" * 72)
for num, label, passed in results:
    status = f"{GREEN}PASS{RESET}" if passed else f"{RED}FAIL{RESET}"
    print(f"  #{num:<5} {label:<52} {status}")

print()
if pct == 100:
    print(f"{GREEN}{BOLD}  ✓ All checks passed — audit issues appear resolved.{RESET}")
elif pct >= 70:
    print(f"{YELLOW}{BOLD}  ⚠ Partial resolution — review FAIL items above.{RESET}")
else:
    print(f"{RED}{BOLD}  ✗ Many checks failed — significant work remains.{RESET}")
print()
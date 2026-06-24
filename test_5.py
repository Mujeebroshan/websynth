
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

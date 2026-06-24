
import sys, asyncio
sys.path.insert(0, 'agents')
from src.nodes.apply_fix_node import apply_fix
async def run():
    state = {"generated_output_path": "path/output.zip", "job_id": "1", "iterations": 1}
    res = await apply_fix(state)
    print("After call state updates:", res)
asyncio.run(run())

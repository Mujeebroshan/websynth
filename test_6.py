
import sys, asyncio
sys.path.insert(0, 'agents')
from src.nodes.fidelity_scorer_node import fidelity_scorer
async def run():
    state = {"score": 50.0, "job_id": "1"}
    for _ in range(5):
        state.update(await fidelity_scorer(state))
        print("Score:", state.get("score"))
asyncio.run(run())

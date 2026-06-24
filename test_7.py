
import sys, asyncio
sys.path.insert(0, 'agents')
from src.nodes.error_classifier_node import error_classifier
async def run():
    state = {"job_id": "1"}
    for i in range(10):
        res = await error_classifier(state)
        print(f"Call {i+1} category:", res.get("error_classification"))
asyncio.run(run())

import asyncio
from src.prompts.component_prompt import COMPONENT_SYSTEM_PROMPT, build_component_user_prompt

class ComponentGenerator:
    def __init__(self, llm_client, env):
        self.llm = llm_client
        self.env = env
        self.template = env.get_template("component.j2")
        self.semaphore = asyncio.Semaphore(5)

    async def generate_single(self, spec, design_tokens):
        async with self.semaphore:
            prompt = build_component_user_prompt(spec.model_dump(), "nextjs", design_tokens.model_dump())
            code = await self.llm.generate_completion(COMPONENT_SYSTEM_PROMPT, prompt)
            code = code.replace('```tsx', '').replace('```typescript', '').replace('```jsx', '').replace('```', '').strip()
            # If it's just raw JSX, wrap it. We'll assume the LLM generates the full component code based on our prompt.
            return {f"components/{spec.id}.tsx": code}

    async def generate(self, component_tree, design_tokens) -> dict:
        files = {}
        tasks = []
        for child in component_tree.children:
            tasks.append(self.generate_single(child, design_tokens))
            
        results = await asyncio.gather(*tasks)
        for res in results:
            files.update(res)
        return files

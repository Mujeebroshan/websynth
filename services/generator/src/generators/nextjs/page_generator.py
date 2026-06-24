from src.prompts.layout_prompt import LAYOUT_SYSTEM_PROMPT, build_layout_user_prompt

class PageGenerator:
    def __init__(self, llm_client, env):
        self.llm = llm_client
        self.env = env
        self.layout_template = env.get_template("layout.j2")
        self.page_template = env.get_template("page.j2")

    async def generate(self, component_tree) -> dict:
        component_names = [c.id for c in component_tree.children]
        prompt = build_layout_user_prompt(component_names, "nextjs")
        code = await self.llm.generate_completion(LAYOUT_SYSTEM_PROMPT, prompt)
        code = code.replace('```tsx', '').replace('```jsx', '').replace('```', '').strip()
        
        return {
            "app/page.tsx": code,
            "app/layout.tsx": self.layout_template.render()
        }

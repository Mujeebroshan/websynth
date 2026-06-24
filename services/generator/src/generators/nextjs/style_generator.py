from src.prompts.style_prompt import STYLE_SYSTEM_PROMPT, build_style_user_prompt

class StyleGenerator:
    def __init__(self, llm_client, env):
        self.llm = llm_client
        self.env = env
        self.template = env.get_template("global_css.j2")

    async def generate(self, design_tokens) -> dict:
        prompt = build_style_user_prompt(design_tokens.model_dump(), "nextjs")
        code = await self.llm.generate_completion(STYLE_SYSTEM_PROMPT, prompt)
        code = code.replace('```css', '').replace('```', '').strip()
        
        # Build root vars
        root_vars = []
        for key, val in design_tokens.colors.items():
            root_vars.append(f"  --color-{key}: {val};")
            
        return {
            "app/globals.css": self.template.render(root_vars="\n".join(root_vars), global_styles=code)
        }

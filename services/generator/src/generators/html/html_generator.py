import asyncio
from src.prompts.layout_prompt import LAYOUT_SYSTEM_PROMPT, build_layout_user_prompt
from src.prompts.component_prompt import COMPONENT_SYSTEM_PROMPT, build_component_user_prompt
from .css_generator import CSSGenerator
from .js_generator import JSGenerator
from src.generators.animations.animation_dispatcher import AnimationDispatcher

class HTMLGenerator:
    def __init__(self, llm_client, env):
        self.llm = llm_client
        self.env = env
        self.css = CSSGenerator(llm_client, env)
        self.js = JSGenerator(llm_client, env)
        self.animations = AnimationDispatcher(llm_client, env)
        self.semaphore = asyncio.Semaphore(5)

    async def generate_component_with_limit(self, spec, design_tokens):
        async with self.semaphore:
            prompt = build_component_user_prompt(spec.model_dump(), "html", design_tokens.model_dump())
            code = await self.llm.generate_completion(COMPONENT_SYSTEM_PROMPT, prompt)
            return code.replace('```html', '').replace('```', '').strip()

    async def generate(self, analysis_result) -> dict:
        # Generate components concurrently
        components = []
        if analysis_result.component_tree.children:
            tasks = [self.generate_component_with_limit(c, analysis_result.design_tokens) for c in analysis_result.component_tree.children]
            components = await asyncio.gather(*tasks)

        # Generate animations
        animation_code = ""
        if hasattr(analysis_result, "animation_inventory") and analysis_result.animation_inventory:
            anim_tasks = [self.animations.generate_animation(a, "html") for a in analysis_result.animation_inventory]
            anim_results = await asyncio.gather(*anim_tasks)
            animation_code = "\n".join([res.get("code", "") for res in anim_results])

        # Generate layout
        layout_prompt = build_layout_user_prompt(components, "html")
        layout_code = await self.llm.generate_completion(LAYOUT_SYSTEM_PROMPT, layout_prompt)
        layout_code = layout_code.replace('```html', '').replace('```', '').strip()

        # Render index.html with animations included
        template = self.env.get_template("base_html.j2")
        index_html = template.render(title="Generated Project", content=layout_code, animations=animation_code)

        # Generate CSS
        css_code = await self.css.generate(analysis_result.design_tokens)

        # Generate JS
        js_code = await self.js.generate()

        return {
            "index.html": index_html,
            "styles/main.css": css_code,
            "js/main.js": js_code,
            "js/animations.js": animation_code # also include as a separate file
        }

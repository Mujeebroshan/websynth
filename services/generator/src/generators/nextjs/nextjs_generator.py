from .component_generator import ComponentGenerator
from .page_generator import PageGenerator
from .style_generator import StyleGenerator
from .config_generator import ConfigGenerator
from .router_generator import RouterGenerator
from .hook_generator import HookGenerator
from src.generators.animations.animation_dispatcher import AnimationDispatcher
import asyncio

class NextJSGenerator:
    def __init__(self, llm_client, env):
        self.llm = llm_client
        self.env = env
        self.components = ComponentGenerator(llm_client, env)
        self.pages = PageGenerator(llm_client, env)
        self.styles = StyleGenerator(llm_client, env)
        self.configs = ConfigGenerator(env)
        self.router = RouterGenerator()
        self.hooks = HookGenerator(llm_client, env)
        self.animations = AnimationDispatcher(llm_client, env)

    async def generate(self, analysis_result) -> dict:
        files = {}
        
        # 1. Configs
        files.update(self.configs.generate(analysis_result.design_tokens))
        
        # 2. Styles
        files.update(await self.styles.generate(analysis_result.design_tokens))
        
        # 3. Components
        comp_files = await self.components.generate(analysis_result.component_tree, analysis_result.design_tokens)
        files.update(comp_files)
        
        # 4. Pages/Layout (App router)
        page_files = await self.pages.generate(analysis_result.component_tree)
        files.update(page_files)
        
        # 5. Hooks
        files.update(await self.hooks.generate(analysis_result.interaction_map))
        
        # 6. Animations
        if hasattr(analysis_result, "animation_inventory") and analysis_result.animation_inventory:
            anim_tasks = [self.animations.generate_animation(a, "nextjs") for a in analysis_result.animation_inventory]
            anim_results = await asyncio.gather(*anim_tasks)
            animation_code = "\n".join([res.get("code", "") for res in anim_results])
            if animation_code:
                files["components/Animations.tsx"] = animation_code
        
        return files

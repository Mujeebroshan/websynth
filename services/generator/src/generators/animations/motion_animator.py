from src.prompts.animation_prompt import ANIMATION_SYSTEM_PROMPT, build_animation_user_prompt
from src.models.animation_spec import AnimationSpec

class MotionAnimator:
    def __init__(self, llm_client, env):
        self.llm = llm_client
        self.env = env
        self.template = env.get_template("motion_animation.j2")

    async def generate(self, spec: AnimationSpec, format: str) -> dict:
        prompt = build_animation_user_prompt(spec.model_dump(), format)
        code = await self.llm.generate_completion(ANIMATION_SYSTEM_PROMPT, prompt)
        return {"code": self.template.render(animation_code=code.strip('`\n '))}

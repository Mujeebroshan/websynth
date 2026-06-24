from .css_animator import CSSAnimator
from .motion_animator import MotionAnimator
from .gsap_animator import GSAPAnimator
from src.models.animation_spec import AnimationSpec
from typing import Dict, Any

class AnimationDispatcher:
    def __init__(self, llm_client, env):
        self.css = CSSAnimator(llm_client, env)
        self.motion = MotionAnimator(llm_client, env)
        self.gsap = GSAPAnimator(llm_client, env)

    async def generate_animation(self, spec: AnimationSpec, format: str) -> Dict[str, Any]:
        if spec.tier == "CSS":
            return await self.css.generate(spec, format)
        elif spec.tier == "Motion":
            return await self.motion.generate(spec, format)
        elif spec.tier == "GSAP":
            return await self.gsap.generate(spec, format)
        return {"code": ""}

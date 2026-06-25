import json
import os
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

    async def generate_animation(self, spec: AnimationSpec, format: str, user_allow_gsap: bool = False) -> Dict[str, Any]:
        result = {"code": ""}
        tier = spec.tier
        
        if tier == "GSAP" and not user_allow_gsap:
            tier = "Motion" # Fallback if GSAP is not allowed
            
        if tier == "GSAP":
            result = await self.gsap.generate(spec, format)
            # Write GSAP license warning
            with open("GSAP_LICENSE_WARNING.md", "w") as f:
                f.write("# GSAP License Warning\n\nYou are using GSAP. Ensure you have the appropriate license for commercial use.")
        elif tier == "Motion":
            result = await self.motion.generate(spec, format)
            # If Motion fails (e.g. empty output), fallback to CSS
            if not result.get("code"):
                result = await self.css.generate(spec, format)
        else:
            result = await self.css.generate(spec, format)
            
        return result

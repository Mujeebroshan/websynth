from typing import Optional
from typing import Dict, Any, List
from src.clients.llm_client import LLMClient
from src.prompts.animation_analysis_prompt import ANIMATION_ANALYSIS_PROMPT
from src.models.animation_spec import AnimationSpec
from pydantic import ValidationError

class AnimationAnalyzer:
    def __init__(self, model: Optional[str] = None, api_key: Optional[str] = None):
        self.llm = LLMClient(model=model, api_key=api_key)

    async def analyze(self, data: Dict[str, Any]) -> List[AnimationSpec]:
        user_prompt = f"Analyze the following data: {str(data)}"
        result = await self.llm.generate_json(ANIMATION_ANALYSIS_PROMPT, user_prompt)
        
        animations = []
        if result and "animations" in result:
            for anim_data in result["animations"]:
                try:
                    anim_data.setdefault("id", "anim_" + str(len(animations)))
                    anim_data.setdefault("target_component_id", "root")
                    anim_data.setdefault("tier", "CSS")
                    anim_data.setdefault("trigger", "load")
                    animations.append(AnimationSpec(**anim_data))
                except ValidationError:
                    pass
        return animations

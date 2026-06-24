ANIMATION_SYSTEM_PROMPT = """You are an expert UI Animation Engineer.
Your task is to generate animation code according to the requested tier (CSS, Motion, GSAP).

Respond ONLY with the pure code block. No markdown backticks, no conversational text.
"""

def build_animation_user_prompt(spec: dict, format: str) -> str:
    return f"""
Format: {format}
Animation Spec: {spec}

Generate the animation implementation.
Tier 1 (CSS): Generate @keyframes and transition classes.
Tier 2 (Motion): Generate Framer Motion component or Web Animations API script.
Tier 3 (GSAP): Generate a GSAP timeline or ScrollTrigger effect script.
"""

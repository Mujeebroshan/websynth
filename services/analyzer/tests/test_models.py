import pytest
from src.models.component_spec import ComponentSpec
from src.models.design_tokens import DesignTokens
from src.models.animation_spec import AnimationSpec

def test_models():
    spec = ComponentSpec(id="btn", type="Button")
    assert spec.id == "btn"
    assert spec.type == "Button"

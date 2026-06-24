import pytest
from src.anti_detection.user_agent_rotator import UserAgentRotator

def test_user_agent_rotator():
    rotator = UserAgentRotator()
    agent = rotator.get_random()
    assert "Mozilla" in agent

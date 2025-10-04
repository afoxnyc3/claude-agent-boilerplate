"""
Unit tests for the agent module
"""

import os
import sys

import pytest

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent import get_activity_text, send_query_simple


class MockMessage:
    """Mock message for testing activity extraction"""

    def __init__(self, class_name, content=None):
        self.__class__.__name__ = class_name
        self.content = content


def test_get_activity_text_assistant_thinking():
    """Test activity text extraction for assistant thinking"""
    msg = MockMessage("AssistantMessage", [])
    assert get_activity_text(msg) == "🤖 Thinking..."


def test_get_activity_text_assistant_tool_use():
    """Test activity text extraction for assistant tool use"""

    class MockTool:
        def __init__(self):
            self.name = "WebSearch"

    msg = MockMessage("AssistantMessage", [MockTool()])
    assert get_activity_text(msg) == "🤖 Using: WebSearch()"


def test_get_activity_text_user():
    """Test activity text extraction for user message"""
    msg = MockMessage("UserMessage")
    assert get_activity_text(msg) == "✓ Tool completed"


def test_get_activity_text_unknown():
    """Test activity text extraction for unknown message type"""
    msg = MockMessage("UnknownMessage")
    assert get_activity_text(msg) is None


@pytest.mark.asyncio
async def test_send_query_simple_basic():
    """
    Test basic query functionality
    Note: This requires ANTHROPIC_API_KEY in environment
    """
    if not os.environ.get("ANTHROPIC_API_KEY"):
        pytest.skip("ANTHROPIC_API_KEY not set")

    result = await send_query_simple("Say 'test successful' and nothing else")

    assert result is not None
    assert isinstance(result, str)
    assert len(result) > 0


@pytest.mark.asyncio
async def test_send_query_with_tools():
    """
    Test query with specific tools
    Note: This requires ANTHROPIC_API_KEY in environment
    """
    if not os.environ.get("ANTHROPIC_API_KEY"):
        pytest.skip("ANTHROPIC_API_KEY not set")

    # Import the full function
    from agent import send_query

    result, messages = await send_query(
        prompt="Read the file data/example.json and tell me how many items are in it",
        allowed_tools=["Read"],
    )

    assert result is not None
    assert len(messages) > 0


# Add more tests as needed for your specific agent functionality

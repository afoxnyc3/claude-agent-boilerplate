"""
Integration tests for end-to-end agent workflows
"""

import os
import sys

import pytest

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.mark.asyncio
async def test_agent_basic_workflow():
    """Test basic agent interaction workflow"""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        pytest.skip("ANTHROPIC_API_KEY not set")

    from agent import send_query

    # Test simple query
    result, messages = await send_query("What is 2+2? Answer with just the number.")

    assert result is not None
    assert "4" in result


@pytest.mark.asyncio
async def test_agent_with_file_reading():
    """Test agent can read and process files"""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        pytest.skip("ANTHROPIC_API_KEY not set")

    from agent import send_query

    result, messages = await send_query(
        prompt="Read data/example.json and tell me the total_value from the summary",
        allowed_tools=["Read"],
    )

    assert result is not None
    assert "825" in result or "total_value" in result.lower()


@pytest.mark.asyncio
async def test_agent_multi_turn_conversation():
    """Test multi-turn conversation capability"""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        pytest.skip("ANTHROPIC_API_KEY not set")

    from agent import send_query

    # First query
    result1, _ = await send_query(
        "I'm thinking of a number between 1 and 10. It's 7. Remember this."
    )

    # Second query with context
    result2, _ = await send_query(
        "What number was I thinking of?", continue_conversation=True
    )

    assert result2 is not None
    assert "7" in result2


@pytest.mark.asyncio
async def test_agent_with_bash_script():
    """Test agent can execute bash scripts"""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        pytest.skip("ANTHROPIC_API_KEY not set")

    from agent import send_query

    result, messages = await send_query(
        prompt="Run the example script with input 'Hello World' using: python scripts/example_script.py 'Hello World'",
        allowed_tools=["Bash"],
    )

    assert result is not None
    # Should mention analysis or processing results


# Add more integration tests for your specific workflows

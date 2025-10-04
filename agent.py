"""
Agent Boilerplate - Production-ready Claude Code SDK agent template
Includes all patterns from the tutorial: tools, subagents, hooks, output styles
"""

import asyncio
import json
import os
from collections.abc import Callable
from typing import Any, Literal

from dotenv import load_dotenv

from claude_code_sdk import ClaudeCodeOptions, ClaudeSDKClient

load_dotenv()


def get_activity_text(msg) -> str | None:
    """Extract activity text from a message for logging/display"""
    try:
        if "Assistant" in msg.__class__.__name__:
            if hasattr(msg, "content") and msg.content:
                first_content = msg.content[0] if isinstance(msg.content, list) else msg.content
                if hasattr(first_content, "name"):
                    return f"🤖 Using: {first_content.name}()"
            return "🤖 Thinking..."
        elif "User" in msg.__class__.__name__:
            return "✓ Tool completed"
    except (AttributeError, IndexError):
        pass
    return None


def print_activity(msg) -> None:
    """Print activity to console"""
    activity = get_activity_text(msg)
    if activity:
        print(activity)


async def send_query(
    prompt: str,
    continue_conversation: bool = False,
    permission_mode: Literal["default", "plan", "acceptEdits"] = "default",
    output_style: str | None = None,
    activity_handler: Callable[[Any], None | Any] = print_activity,
    model: str = "claude-sonnet-4-20250514",
    max_turns: int = 50,
    allowed_tools: list[str] | None = None,
    mcp_servers: dict[str, Any] | None = None,
    system_prompt: str | None = None,
) -> tuple[str | None, list]:
    """
    Send a query to the agent with full configuration options.

    Args:
        prompt: The query to send (can include slash commands)
        continue_conversation: Continue the previous conversation if True
        permission_mode: "default" (execute), "plan" (think only), or "acceptEdits"
        output_style: Override output style (e.g., "concise", "detailed")
        activity_handler: Callback for activity updates (supports sync/async)
        model: Claude model to use (default: sonnet-4)
        max_turns: Maximum conversation turns (default: 50)
        allowed_tools: List of tools agent can use without approval
        mcp_servers: MCP server configuration for external integrations
        system_prompt: Override system prompt (uses CLAUDE.md if not provided)

    Returns:
        Tuple of (result_text, messages) - result is the final response, messages is full conversation

    Features automatically included (if configured in .claude/):
        - Memory: CLAUDE.md context loaded from working directory
        - Subagents: Defined in .claude/agents/*.md via Task tool
        - Custom scripts: Python scripts accessible via Bash tool
        - Slash commands: Expanded from .claude/commands/*.md
        - Output styles: Custom styles from .claude/output-styles/*.md
        - Hooks: Triggered based on .claude/settings.local.json
    """

    # Default system prompt - customize for your agent
    default_system_prompt = """You are a helpful AI agent built with the Claude Code SDK.

You have access to custom Python scripts in the scripts/ directory via the Bash tool.
You can access data files in the data/ directory via the Read tool.
You may have specialized subagents available via the Task tool - check .claude/agents/ for details.

Always be helpful, accurate, and efficient in your responses."""

    # Build options dictionary
    options_dict = {
        "model": model,
        "allowed_tools": allowed_tools
        or [
            "Task",  # Enable subagent delegation
            "Read",
            "Write",
            "Edit",
            "Bash",
            "WebSearch",
        ],
        "continue_conversation": continue_conversation,
        "system_prompt": system_prompt or default_system_prompt,
        "permission_mode": permission_mode,
        "max_turns": max_turns,
        "cwd": os.path.dirname(os.path.abspath(__file__)),  # Agent's working directory
    }

    # Add optional configurations
    if output_style:
        options_dict["settings"] = json.dumps({"outputStyle": output_style})

    if mcp_servers:
        options_dict["mcp_servers"] = mcp_servers

    options = ClaudeCodeOptions(**options_dict)

    result = None
    messages = []

    try:
        async with ClaudeSDKClient(options=options) as agent:
            await agent.query(prompt=prompt)
            async for msg in agent.receive_response():
                messages.append(msg)

                # Handle both sync and async activity handlers
                if asyncio.iscoroutinefunction(activity_handler):
                    await activity_handler(msg)
                else:
                    activity_handler(msg)

                # Extract final result
                if hasattr(msg, "result"):
                    result = msg.result

    except Exception as e:
        print(f"❌ Query error: {e}")
        raise

    return result, messages


async def send_query_simple(
    prompt: str,
    continue_conversation: bool = False,
) -> str | None:
    """
    Simplified query function for basic use cases.

    Args:
        prompt: The query to send
        continue_conversation: Continue previous conversation if True

    Returns:
        The agent's response text
    """
    result, _ = await send_query(prompt, continue_conversation=continue_conversation)
    return result


# Example usage patterns
async def example_basic():
    """Example: Basic query"""
    result = await send_query_simple("Hello! What can you help me with?")
    print(f"\n📝 Response: {result}\n")


async def example_with_tools():
    """Example: Query with specific tools"""
    result, messages = await send_query(
        prompt="Search the web for the latest AI news",
        allowed_tools=["WebSearch", "Read"],
    )
    print(f"\n📝 Result: {result}\n")


async def example_with_mcp():
    """Example: Query with MCP server (GitHub)"""
    github_mcp = {
        "github": {
            "command": "docker",
            "args": [
                "run",
                "-i",
                "--rm",
                "-e",
                "GITHUB_PERSONAL_ACCESS_TOKEN",
                "ghcr.io/github/github-mcp-server",
            ],
            "env": {"GITHUB_PERSONAL_ACCESS_TOKEN": os.environ.get("GITHUB_TOKEN")},
        }
    }

    result, messages = await send_query(
        prompt="Check the latest issues in anthropics/claude-code-sdk-python",
        mcp_servers=github_mcp,
        allowed_tools=["mcp__github"],
    )
    print(f"\n📝 Result: {result}\n")


async def example_multi_turn():
    """Example: Multi-turn conversation"""
    # First query
    result1 = await send_query_simple("What is the capital of France?")
    print(f"\n1st response: {result1}\n")

    # Follow-up query (continues conversation)
    result2 = await send_query_simple(
        "What's the population?", continue_conversation=True
    )
    print(f"\n2nd response: {result2}\n")


async def example_with_planning():
    """Example: Use plan mode to get a strategy first"""
    result, messages = await send_query(
        prompt="Help me organize a data analysis pipeline for customer churn prediction",
        permission_mode="plan",
    )
    print(f"\n📋 Plan: {result}\n")

    # If plan looks good, execute it
    # result2, messages2 = await send_query(
    #     prompt="Execute the plan",
    #     continue_conversation=True,
    #     permission_mode="default"
    # )


async def main():
    """Main entry point - customize for your agent"""
    print("🤖 Agent Boilerplate Started\n")
    print("=" * 60)

    # Run example
    await example_basic()

    # Uncomment to try other examples:
    # await example_with_tools()
    # await example_multi_turn()
    # await example_with_planning()
    # await example_with_mcp()


if __name__ == "__main__":
    asyncio.run(main())

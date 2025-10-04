#!/usr/bin/env python3
"""
CLI Deployment - Command-line interface for the agent
Perfect for quick MVP and local testing
"""

import argparse
import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from agent import send_query, send_query_simple


def print_banner():
    """Print CLI banner"""
    print("\n" + "=" * 60)
    print("🤖 AGENT CLI")
    print("=" * 60 + "\n")


async def interactive_mode():
    """Run agent in interactive mode"""
    print_banner()
    print("Interactive mode - Type 'exit' to quit\n")

    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()

            if user_input.lower() in ["exit", "quit", "q"]:
                print("\n👋 Goodbye!\n")
                break

            if not user_input:
                continue

            # Send query to agent
            print()
            result = await send_query_simple(
                user_input, continue_conversation=True
            )

            # Print response
            print(f"\n🤖 Agent: {result}\n")

        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!\n")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


async def single_query_mode(query: str, output_style: str = None):
    """Run a single query and exit"""
    print_banner()

    result, messages = await send_query(
        query,
        output_style=output_style,
    )

    print(f"\n📝 Result:\n{result}\n")
    print("=" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="CLI interface for Claude Code SDK agent"
    )
    parser.add_argument(
        "query",
        nargs="?",
        help="Single query to run (omit for interactive mode)"
    )
    parser.add_argument(
        "-i", "--interactive",
        action="store_true",
        help="Run in interactive mode"
    )
    parser.add_argument(
        "-s", "--style",
        type=str,
        choices=["concise", "detailed"],
        help="Output style for responses"
    )

    args = parser.parse_args()

    # Run appropriate mode
    if args.interactive or not args.query:
        asyncio.run(interactive_mode())
    else:
        asyncio.run(single_query_mode(args.query, args.style))


if __name__ == "__main__":
    main()

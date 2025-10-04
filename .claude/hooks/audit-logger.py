#!/usr/bin/env python3
"""
PostToolUse hook: Logs all tool usage for audit and compliance
Tracks what tools were used, when, and with what inputs
"""

import json
import os
import sys
from datetime import datetime


def log_tool_usage(tool_name, tool_input, tool_response):
    """Log tool usage to audit trail"""

    # Prepare log file path
    log_file = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "../../logs/audit.json"
    )

    try:
        # Load existing log or create new
        if os.path.exists(log_file):
            with open(log_file) as f:
                log_data = json.load(f)
        else:
            log_data = {"tool_usage": []}

        # Create log entry
        entry = {
            "timestamp": datetime.now().isoformat(),
            "tool": tool_name,
            "input_summary": str(tool_input)[:200],  # Truncate for safety
            "success": not tool_response.get("is_error", False),
        }

        # Add to log
        log_data["tool_usage"].append(entry)

        # Keep only last 1000 entries
        log_data["tool_usage"] = log_data["tool_usage"][-1000:]

        # Save updated log
        os.makedirs(os.path.dirname(log_file), exist_ok=True)
        with open(log_file, "w") as f:
            json.dump(log_data, f, indent=2)

        print(f"✓ Logged tool usage: {tool_name}", file=sys.stderr)

    except Exception as e:
        print(f"Warning: Audit logging error: {e}", file=sys.stderr)


# Main execution
if __name__ == "__main__":
    try:
        # Read input from stdin
        input_data = json.load(sys.stdin)

        tool_name = input_data.get("tool_name", "")
        tool_input = input_data.get("tool_input", {})
        tool_response = input_data.get("tool_response", {})

        # Log the tool usage
        log_tool_usage(tool_name, tool_input, tool_response)

        # Always exit successfully
        sys.exit(0)

    except Exception as e:
        print(f"Hook error: {e}", file=sys.stderr)
        sys.exit(0)

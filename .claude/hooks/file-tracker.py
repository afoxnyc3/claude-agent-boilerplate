#!/usr/bin/env python3
"""
PostToolUse hook: Tracks file writes and edits
Maintains history of all file changes for version tracking
"""

import json
import os
import sys
from datetime import datetime


def track_file_change(tool_name, tool_input, tool_response):
    """Log file creation/modification for tracking"""

    # Get file path from tool input
    file_path = tool_input.get("file_path", "")

    if not file_path:
        return

    # Prepare history file path
    history_file = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "../../logs/file_history.json"
    )

    try:
        # Load existing history or create new
        if os.path.exists(history_file):
            with open(history_file) as f:
                history = json.load(f)
        else:
            history = {"file_changes": []}

        # Determine action type
        action = "created" if tool_name == "Write" else "modified"

        # Calculate size if content available
        content = tool_input.get("content", "") or tool_input.get("new_string", "")
        change_size = len(content) if content else 0

        # Create history entry
        entry = {
            "timestamp": datetime.now().isoformat(),
            "file": os.path.basename(file_path),
            "path": file_path,
            "action": action,
            "size": change_size,
            "tool": tool_name,
        }

        # Add to history
        history["file_changes"].append(entry)

        # Keep only last 500 entries
        history["file_changes"] = history["file_changes"][-500:]

        # Save updated history
        os.makedirs(os.path.dirname(history_file), exist_ok=True)
        with open(history_file, "w") as f:
            json.dump(history, f, indent=2)

        print(f"✓ Tracked file change: {os.path.basename(file_path)}", file=sys.stderr)

    except Exception as e:
        print(f"Warning: File tracking error: {e}", file=sys.stderr)


# Main execution
if __name__ == "__main__":
    try:
        # Read input from stdin
        input_data = json.load(sys.stdin)

        tool_name = input_data.get("tool_name", "")
        tool_input = input_data.get("tool_input", {})
        tool_response = input_data.get("tool_response", {})

        # Track the file change
        track_file_change(tool_name, tool_input, tool_response)

        # Always exit successfully
        sys.exit(0)

    except Exception as e:
        print(f"Hook error: {e}", file=sys.stderr)
        sys.exit(0)

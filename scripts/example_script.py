#!/usr/bin/env python3
"""
Example Python Script - Template for custom agent tools
This demonstrates how to create procedural tools that agents can execute via Bash
"""

import argparse
import json
import sys


def process_data(input_value: str, operation: str = "analyze") -> dict:
    """
    Example function that processes data.

    Args:
        input_value: The data to process
        operation: The operation to perform (analyze, transform, validate)

    Returns:
        Dictionary with processing results
    """

    results = {
        "input": input_value,
        "operation": operation,
        "success": True,
    }

    if operation == "analyze":
        results["analysis"] = {
            "length": len(input_value),
            "word_count": len(input_value.split()),
            "type": "text" if input_value.isalpha() else "mixed"
        }

    elif operation == "transform":
        results["transformed"] = {
            "uppercase": input_value.upper(),
            "lowercase": input_value.lower(),
            "title": input_value.title()
        }

    elif operation == "validate":
        results["validation"] = {
            "is_empty": len(input_value) == 0,
            "has_numbers": any(char.isdigit() for char in input_value),
            "has_special_chars": not input_value.isalnum()
        }

    else:
        results["success"] = False
        results["error"] = f"Unknown operation: {operation}"

    return results


def main():
    parser = argparse.ArgumentParser(
        description="Example script for agent tool integration"
    )
    parser.add_argument(
        "input",
        type=str,
        help="Input data to process"
    )
    parser.add_argument(
        "--operation",
        type=str,
        choices=["analyze", "transform", "validate"],
        default="analyze",
        help="Operation to perform (default: analyze)"
    )
    parser.add_argument(
        "--format",
        type=str,
        choices=["json", "text"],
        default="json",
        help="Output format (default: json)"
    )

    args = parser.parse_args()

    # Process the data
    results = process_data(args.input, args.operation)

    # Output results
    if args.format == "json":
        print(json.dumps(results, indent=2))
    else:
        print(f"\n=== PROCESSING RESULTS ===")
        print(f"Input: {results['input']}")
        print(f"Operation: {results['operation']}")
        print(f"Success: {results['success']}")

        if results['success']:
            for key, value in results.items():
                if key not in ['input', 'operation', 'success']:
                    print(f"\n{key.upper()}:")
                    if isinstance(value, dict):
                        for k, v in value.items():
                            print(f"  {k}: {v}")
                    else:
                        print(f"  {value}")
        else:
            print(f"Error: {results.get('error', 'Unknown error')}")


if __name__ == "__main__":
    main()

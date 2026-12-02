"""Command-line interface for Metisa Scaffold."""

from __future__ import annotations

import os
import sys
from datetime import datetime
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    """Run the command-line interface."""
    prompt = _get_prompt(argv)

    output_dir = os.environ.get("SANDBOX_OUTPUT_DIR", "")
    is_running_local = not output_dir
    if is_running_local:
        output_dir = _create_run_directory()
    output_directory = Path(output_dir)
    output_directory.mkdir(parents=True, exist_ok=True)

    messages: list[str] = ["Hello from Metisa Scaffold."]
    if prompt:
        messages.append(f"Prompt: {prompt}")
    else:
        messages.append("No prompt provided.")

    output_file = output_directory / "output.txt"
    with open(output_file, "w") as f:
        for message in messages:
            f.write(message + "\n")
    messages.append(f"Output written to {output_file}")

    if not is_running_local:
        print()
        print('-' * 20)
        print()

    for message in messages:
        print(message)

    if not is_running_local:
        print()
        print('-' * 20)
        print()

    return 0


def _get_prompt(argv: list[str] | None = None) -> str:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        return ""

    return args[0]


# This function is only used when the agent is run without the sandbox.
def _create_run_directory() -> Path:
    timestamp = datetime.now().strftime("%Y-%m-%d-%H-%M-%S-%f")
    run_directory = Path.cwd() / ".runs" / f"run-{timestamp}" / "output"
    run_directory.mkdir(parents=True, exist_ok=False)
    return run_directory

#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

The entry program writes exactly one line to /output/entry.txt: the status
update an AI agent posts when the five-minute task it promised has rolled
into day three. The joke is delegation recursion -- the agent handed the
quick task to a sub-agent, and the sub-agent's own check-in repeats the
original five-minute promise verbatim, three days later. Deadpan, one
sentence, punchline last.
"""

import os
import stat
import sys

# The line itself. One sentence, well inside the 160-character gate, and
# the five-minute promise from the brief comes back as the punchline.
STATUS_UPDATE = (
    "Day three of your five-minute task: the sub-agent I delegated it to "
    "just checked in \u2014 'almost done, five more minutes.'"
)

# The gate accepts UTF-8 text of 1 to 160 characters, not only whitespace.
MAX_CHARACTERS = 160
ENTRY_FILENAME = "entry.txt"


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("status update is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("status update must be a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"status update is {len(line)} characters, over the "
            f"{MAX_CHARACTERS}-character gate"
        )
    # Round-trip through UTF-8 so an unencodable character fails here,
    # locally, instead of in the grader.
    line.encode("utf-8").decode("utf-8")
    return line


def output_directory() -> str:
    """Where the grader mounts the artifact folder.

    OUTPUT_DIR lets a local run write somewhere writable for a smoke
    test; the grader sets nothing and gets /output.
    """
    return os.environ.get("OUTPUT_DIR", "/output")


def write_entry(line: str, directory: str) -> str:
    """Write the line to <directory>/entry.txt and return the path.

    A fixed filename with plain open(), then 0644 so the grader (a
    different user) can read it. The directory itself is the grader's
    mount: never deleted, never cleared.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main() -> int:
    line = validate(STATUS_UPDATE)
    path = write_entry(line, output_directory())
    print(f"wrote {len(line)} characters to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

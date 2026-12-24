"""Block ddi-os agents until the project documents are confirmed."""

import json
import os
import re
import sys
from pathlib import Path

KICKOFF = "ddi-os-kickoff"


def is_confirmed(start: Path) -> bool:
    for folder in (start, *start.parents):
        document = folder / "claude-docs" / "PROJECT.md"
        if document.is_file():
            header = re.match(r"---\n(.*?)\n---", document.read_text(encoding="utf-8"), re.S)
            return bool(header and re.search(r"^status:\s*confirmed\b", header[1], re.M))
    return False


def main() -> int:
    event = json.load(sys.stdin)
    agent = str(event.get("tool_input", {}).get("subagent_type", "")).split(":")[-1]
    if not agent.startswith("ddi-os-") or agent == KICKOFF:
        return 0
    if is_confirmed(Path(event.get("cwd") or os.getcwd())):
        return 0
    print(
        "Project documents are missing or not confirmed. "
        "Run the ddi-os-core project-kickoff skill first.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())

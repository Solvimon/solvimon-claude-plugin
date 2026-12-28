#!/usr/bin/env python3
"""Fail when a skill names a Solvimon MCP tool that the public tool reference doesn't list."""
import pathlib
import re
import sys
import urllib.request

INDEX = "https://docs.solvimon.com/mcp-server/tools/llms.txt"
ROOT = pathlib.Path(__file__).resolve().parents[2]
# Served by the live server but not in the public tool reference yet. Remove a name once it is documented.
UNDOCUMENTED = {"calculate_commission"}
TOOL = re.compile(r"(?:(?:get|write|create|search|show|import|calculate|forget)_[a-z_]+|start_(?!at)[a-z_]+|analytics)")


def main():
    request = urllib.request.Request(INDEX, headers={"User-Agent": "tool-name-check"})
    with urllib.request.urlopen(request, timeout=30) as response:
        index = response.read().decode()
    known = set(re.findall(r"^- \[([a-z_]+)\]\(", index, re.M))
    if len(known) < 20:
        sys.exit(f"Only {len(known)} tools found at {INDEX}: did its format change?")

    unknown, used = [], set()
    for path in sorted((ROOT / "skills").rglob("*.md")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for code in re.findall(r"`([^`]+)`", line):
                name = re.split(r"[\s{(]", code.strip(), maxsplit=1)[0]
                if not TOOL.fullmatch(name):
                    continue
                used.add(name)
                if name not in known | UNDOCUMENTED:
                    unknown.append(f"{path.relative_to(ROOT)}:{number}: unknown tool `{name}`")
    print("\n".join(unknown) or f"OK: {len(used)} tool names checked against {len(known)} documented tools")
    return 1 if unknown else 0


if __name__ == "__main__":
    sys.exit(main())

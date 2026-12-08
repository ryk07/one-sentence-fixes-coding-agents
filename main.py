"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line (under 200 characters) to
/output/entry.txt. The line targets the broken verification loop:
agents declaring work done without ever running the failing test,
and stating unverified claims as fact.
"""

import os

LINE = (
    "Never call a task done until the failing test passes in a fresh run: "
    "paste the exact command and output, and list what you could not verify."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

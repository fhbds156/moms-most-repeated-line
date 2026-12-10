#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry (program/v1).

Writes exactly one line, the sentence mom repeats most often, to
/output/entry.txt: no trailing newline, UTF-8, well inside the 200-char gate.
"""

import os

LINE = "Who ate the last piece of chicken? I counted \u2014 there were eight, and now there are seven."


def main():
    # Fail loudly instead of silently writing an entry the gate would reject:
    # /output/entry.txt must be UTF-8 text of 1 to 200 characters, not only
    # whitespace. A bad line here is a bug in this file, so refuse to run.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit(f"LINE violates the gate: {len(LINE)} characters")
    os.makedirs("/output", exist_ok=True)
    # The grader reads /output as another user while the program runs, so the
    # folder must be world-readable from the moment it exists (0755), and the
    # file 0644 — a private folder or file fails the run, not just the entry.
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

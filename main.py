#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest One-Line Excuse for Wearing Pajamas All Day".

The excuse: the jeans opened a performance review about November's eating,
so pajamas won the day. Writes exactly one line (1-200 characters) to
/output/entry.txt after checking it against the contest gate.
"""

import os
import sys

LINE = (
    "I tried jeans at 9 and they brought up everything I ate in November, "
    "so it's pajamas today\u2014we don't do performance reviews at home."
)

MAX_CHARS = 200
REQUIRED_BEATS = ("jeans at 9", "November", "pajamas today", "performance reviews")


def validate(line: str) -> list[str]:
    """Return rule violations; empty list means the line passes the gate."""
    problems = []
    if not line.strip():
        problems.append("line is empty")
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} characters, over the {MAX_CHARS} limit")
    for beat in REQUIRED_BEATS:
        if beat not in line:
            problems.append(f"missing beat: {beat!r}")
    return problems


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"OK: one line, {len(LINE)} of at most {MAX_CHARS} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

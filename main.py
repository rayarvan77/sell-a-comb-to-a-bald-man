"""Sell a comb to a bald man -- in one line.

Entry for the make.fun bounty "Sell a Comb to a Bald Man in One Line"
(https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da).

The program holds the sales line as a constant, validates it against the
competition gate (one line, 1-199 characters, no stray whitespace), prints it
and writes it to /output/entry.txt. Pure Python 3 standard library, fully
deterministic: the same input always produces the same output.
"""

import os
import sys

LINE = (
    "Only $4 \u2014 this comb keeps your last three hairs in perfect "
    "formation and polishes the rest of your head to a mirror shine."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> list[str]:
    """Return a list of gate violations for *line* (empty means valid)."""
    problems: list[str] = []
    if not line:
        problems.append("line is empty")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line must be exactly one line")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    if len(line) < 1:
        problems.append("line must be at least 1 character")
    if "  " in line:
        problems.append("line contains a double space")
    if any(ord(ch) < 32 for ch in line):
        problems.append("line contains a control character")
    if not line.endswith((".", "!", "?")):
        problems.append("line must end with a sentence mark")
    if "comb" not in line.lower():
        problems.append("line must name the comb being sold")
    if "$" not in line and not any(ch.isdigit() for ch in line):
        problems.append("line must give a price, a reason or a nudge")
    return problems


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

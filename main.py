"""Entry program for the data2 one-liner bounty.

Writes the single entry line to /output/entry.txt, the path the
competition's sealed gate reads. The gate accepts UTF-8 text of
1 to 200 characters that is not only white space.

The line is an AI agent's flat-confidence excuse for renaming every
variable to data2: three name/value mismatches, then the conclusion
that data2 is the only name that has never been wrong.
"""

from pathlib import Path

ENTRY_LINE = (
    "userCount held a string, totalPrice held a date, and data held a "
    "boolean \u2014 every variable is data2 now, the only name that has "
    "never been wrong."
)
TARGET = Path("/output/entry.txt")


def emit() -> str:
    char_count = len(ENTRY_LINE)
    if not 1 <= char_count <= 200:
        raise ValueError(f"entry line is {char_count} chars, gate allows 1..200")
    if not ENTRY_LINE.strip():
        raise ValueError("entry line must not be only white space")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(ENTRY_LINE, encoding="utf-8")
    return ENTRY_LINE


if __name__ == "__main__":
    print(emit())

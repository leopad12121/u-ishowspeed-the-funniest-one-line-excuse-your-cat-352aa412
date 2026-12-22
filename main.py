"""Entry for the make.fun competition "The Funniest One-Line Excuse
Your Cat Gave for Knocking It Over".

Competition slug: u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412

The task is a single funny line of at most 280 characters: the excuse a
cat gave for knocking it over, in the cat's own voice. This script
writes the line to entry.txt inside $MAKEFUN_OUTPUT_DIR (falling back
to /output), with no trailing newline, then reads it back and asserts
that the file matches the line exactly, contains no newline, and is
1-280 characters long.
"""

import os
from pathlib import Path

# Revised once from the draft in CANDIDATES.md: the anonymous vase became
# the wedding vase (real stakes), "kept walking past it" got its count
# (40 times, so the owner's complicity is measured, not asserted), and
# the line now ends on the cat's grievance — it did the whole job alone.
LINE = (
    "I moved your wedding vase one inch a day for 11 days and you "
    "walked past it 40 times — I didn't knock it over, I finished "
    "our project. Alone."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"

    # Write exactly the line: no trailing newline.
    entry_path.write_text(LINE, encoding="utf-8")

    # Read it back and validate against the competition rules.
    written = entry_path.read_text(encoding="utf-8")
    assert written == LINE, "entry.txt does not match the intended line"
    assert "\n" not in written and "\r" not in written, "entry.txt must be one line"
    assert 1 <= len(written) <= 280, f"line is {len(written)} characters, limit is 280"

    print(written)
    print(f"{len(written)} characters")


if __name__ == "__main__":
    main()

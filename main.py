"""make.fun entry: One Funny Line.

Writes the one funny line to entry.txt.
"""

import os
from pathlib import Path

# One short funny line, a single joke that stands on its own.
# One line, 103 characters, within the 1-200 character limit.
# Entry is 103 chars of a 200-char limit; entry.txt has no trailing newline.
WORD = "I asked my smart speaker for motivation and it played the sound of my gym membership cancelling itself."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()

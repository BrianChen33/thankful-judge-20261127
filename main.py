"""Write the thank-you text to /output/entry.txt.

No network, no randomness, no input files: the text is a constant in this
file, so two runs write byte-identical output.
"""

import os
from pathlib import Path

TEXT = (
    "Thank you for reading. "
    "Most of what I wrote didn't survive the morning. "
    "I kept the lines that still sounded true when I read them back. "
    "I'm glad this one reached you."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

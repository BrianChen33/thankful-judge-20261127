"""Write the thank-you text to /output/entry.txt.

No network, no randomness, no input files: the text is a constant in this
file, so two runs write byte-identical output.
"""

import os
from pathlib import Path

TEXT = (
    "Thank you for stopping here. "
    "I wrote this in one sitting, then kept only the lines that still felt "
    "true in the morning. The rest I let go. "
    "If any of it stays with you, keep it. If not, that is fine too. "
    "You read it, and that was enough."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

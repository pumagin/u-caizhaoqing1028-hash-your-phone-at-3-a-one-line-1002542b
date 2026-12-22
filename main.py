"""Write the dying phone's one-line farewell to entry.txt."""

import os
from pathlib import Path

LINE = (
    "At 3%, don't cry: I saw your 3 a.m. searches, your ex's profile, "
    "and that unsent draft — I'm taking them all to the grave."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""Write one sentence of developer horror."""

import os
from pathlib import Path

ENTRY = (
    "For 41 days, staging had secretly pointed at production, so when I ran "
    "the cleanup script's 2,317 'test' deletes at 3:07 in the morning, every single one worked.\n"
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

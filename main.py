"""Write the meeting-minutes office one-liner entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Our meeting had so many action items that the minutes now qualify "
    "as a second job with worse lighting."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

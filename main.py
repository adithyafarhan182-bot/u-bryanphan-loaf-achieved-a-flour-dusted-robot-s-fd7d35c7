"""Loaf Achieved: a flour-dusted robot's first sourdough.

Writes the entry picture (loaf.png, shipped beside this file) to
/output/entry.png, creating the output directory when needed.
"""

import shutil
from pathlib import Path


def entry_source() -> Path:
    """The picture that lives next to this script."""
    return Path(__file__).resolve().parent / "loaf.png"


def main() -> None:
    source = entry_source()
    if not source.is_file():
        raise FileNotFoundError(f"entry picture missing: {source}")
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

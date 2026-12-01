"""Cutest Cat Picture Showdown entry.

Writes the AI-generated cat picture bundled with this repository
(cat.jpg: a fluffy orange tabby kitten wedged into a cardboard box,
caught mid-yawn) to the entry output path, /output/entry.png.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "cat.jpg"


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"missing picture file: {SOURCE}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    if target.stat().st_size != SOURCE.stat().st_size:
        raise SystemExit("copied picture is incomplete")
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

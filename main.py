"""Entry program for the make.fun news-image-20261129 bounty.

This repository carries its finished artwork as ``news.png`` beside
this file. When the program runs, it copies that image unchanged to
``entry.png`` in the output directory. Nothing is drawn, fetched or
transformed at run time, so the output is deterministic: two runs
always write exactly the same bytes.
"""

import os
import shutil
from pathlib import Path

IMAGE_NAME = "news.png"
OUTPUT_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"


def source_image() -> Path:
    """Locate the bundled artwork in the directory holding main.py."""
    return Path(__file__).resolve().parent / IMAGE_NAME


def output_path() -> Path:
    """Work out the destination for the entry image.

    MAKEFUN_OUTPUT_DIR, when the environment provides it, overrides
    the default /output directory.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return Path(directory) / OUTPUT_NAME


def main() -> None:
    source = source_image()
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    # Verify the copy landed intact: the entry is judged on these
    # exact bytes, so fail loudly rather than submit a corrupt file.
    if source.stat().st_size != target.stat().st_size:
        raise SystemExit("copy verification failed: size mismatch")
    if source.read_bytes() != target.read_bytes():
        raise SystemExit("copy verification failed: content mismatch")


if __name__ == "__main__":
    main()

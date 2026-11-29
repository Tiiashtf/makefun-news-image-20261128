#!/usr/bin/env python3
"""news-image-20261128 entry (Python 3.13, standard library only).

The entry image is the entry.png beside this file: a newspaper front page
summing up Saturday 28 November 2026 world news, drawn in this session by
a program that rendered the masthead, the lead story and four panels with
flat vector-style art. This program copies it to /output/entry.png.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    # Deterministic by construction: the same fixed file is copied every
    # run, so both grader runs write the same bytes.
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # Never remove the output directory itself: the grader may run this with
    # a root-owned output directory inside a sticky parent, where removing
    # it fails with EPERM. Clear only its contents, then write.
    for child in OUT_DIR.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    shutil.copyfile(SRC, OUT_DIR / "entry.png")


if __name__ == "__main__":
    main()

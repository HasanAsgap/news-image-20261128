"""Entry program for news-image-20261128.

Copies the front-page image (entry.png, drawn by paint.py from the
35 researched stories of Saturday, 28 November 2026) to /output/entry.png.
Deterministic: no network, no clock, no randomness.
"""
import pathlib
import shutil

SRC = pathlib.Path(__file__).with_name("entry.png")
DST = pathlib.Path("/output/entry.png")


def main():
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()

"""Write the printer's one-line excuse to the entry file."""

import os

LINE = (
    "My cyan light blinked for six weeks, you covered it with a sticky note, "
    "so I jammed your boarding pass halfway out and kept the other half."
)


def main():
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

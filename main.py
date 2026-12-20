"""Mom Just Learned to Text: The One-Liner.

Writes the entry line to /output/entry.txt.
"""

import os

LINE = (
    "HI HONEY don't tell your sister I muted her in March. "
    "Best spring of my life. How do I unmute her? LOVE MOM"
)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

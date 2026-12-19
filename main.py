"""Burnt rice rescue entry, final set v1: vent, shallow scoop, spread."""

import os

ENTRY = """1) Lid off, steam out 3 min off the heat.
2) Shallow scoops of top rice onto a plate; never dig to the bottom.
3) Fork into a loose mound; the burnt smell fades as steam escapes."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

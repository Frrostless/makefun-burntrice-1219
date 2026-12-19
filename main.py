"""Burnt rice rescue entry, final set v4: bread slice absorbs smell."""

import os

ENTRY = """1) Never scrape the bottom; take the pot off the heat.
2) Transfer only the pale top rice to a clean bowl.
3) Bread slice on top, lid on 5 min; remove bread, fork-fluff, serve."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

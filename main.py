"""Burnt rice rescue entry, final set v2: cold bath plus lemon."""

import os

ENTRY = """1) Stop cooking: set the pot base in cold sink water 2 min; don't stir.
2) Scoop only the pale top rice into a wide bowl.
3) Toss gently with 1 tsp lemon juice and a fork; serve fluffy."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

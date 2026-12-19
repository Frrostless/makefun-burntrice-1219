"""Burnt rice rescue entry, final set v5 champion: cold towel, leave layer, bread."""

import os

ENTRY = """1) Off heat: set pot on a cold wet towel 2 min; don't stir.
2) Spoon top rice into a wide bowl, stopping 1cm above the scorch.
3) Bread slice on top, lid 5 min; discard bread, fork-fluff."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

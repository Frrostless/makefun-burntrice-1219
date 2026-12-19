"""Burnt rice rescue entry, final set v3: raw onion absorbs smell."""

import os

ENTRY = """1) Don't stir; move the pot off the heat at once.
2) Scoop clean top rice into a bowl, leaving the scorched layer behind.
3) Bury half a raw onion in it, cover 10 min, remove onion, fluff."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Entry program for make.fun competition "Name the Final Boss".

Writes one short original name for a video game's final boss to
/output/entry.txt, as the program/v1 harness requires.
"""

import os

BOSS_NAME = "The Last Threnody"


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 60 characters, not only
    # whitespace, so refuse to write anything that would fail it.
    name = BOSS_NAME.strip()
    if not 1 <= len(name) <= 60:
        raise ValueError(f"boss name must be 1-60 characters, got {len(name)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(name)


if __name__ == "__main__":
    main()

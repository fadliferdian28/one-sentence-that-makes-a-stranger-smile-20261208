#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile.

The program writes a single warm, gently witty sentence to entry.txt
inside the output directory. One sentence only, well under the
280-character cap, no links, no wallet addresses.
"""

import os

SENTENCE = "Somewhere between your laugh and the way you thanked the bus driver, this ordinary Tuesday quietly became the best part of my week."


def main():
    # The gate accepts 1-280 characters; fail loudly instead of
    # shipping an entry the scorer would throw out.
    assert 1 <= len(SENTENCE) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

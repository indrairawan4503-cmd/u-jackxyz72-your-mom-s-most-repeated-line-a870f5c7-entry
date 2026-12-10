#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — variant A (dinner table).

Writes the one line mom drops at the dinner table, every meal, word for
word the way she says it, to /output/entry.txt (and a repo-root copy).
Deterministic, stdlib only, no network.
"""

import os

LINE = "Habisin nasinya, jangan disisain — nasinya nanti nangis, rezekimu seret; makan selagi panas, HP-nya taruh dulu, sayurnya juga dihabisin, jangan cuma ayamnya doang!"


def main():
    os.makedirs("/output", exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "wb") as f:
            f.write(data)
    except OSError:
        pass


if __name__ == "__main__":
    main()

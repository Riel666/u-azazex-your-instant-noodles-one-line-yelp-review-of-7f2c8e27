#!/usr/bin/env python3
"""Write one entry for "Your Instant Noodles' One-Line Yelp Review of Your Life Choices" to /output/entry.txt.

The entry is "Only One Here With a Plan": plain UTF-8 text under the 199-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = "★★☆☆☆ Third packet this week, 2:07 a.m., unwashed mug, essay due at nine — I arrived with seasoning, instructions and an expiry date; I'm still the only one here with a plan."


def main():
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

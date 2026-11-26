"""One-Line Roast: The Gadget You Use Every Day.

Write one sharp original roast to /output/entry.txt.

No network, no randomness, no clock. The line is fixed in this file.

My phone has 128 gigabytes of memory and still can't remember why
I picked it up. All that storage, and the one thing it forgets is me.
"""

import os

TEXT = (
    "My phone has 128 gigabytes of memory and still can't remember "
    "why I picked it up.\n"
)

DEFAULT_OUTPUT_DIR = "/output"
DEST_NAME = "entry.txt"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, DEST_NAME)
    with open(dest, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    with open(dest, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == TEXT, "entry.txt differs from the line after writing"
    print(f"wrote {dest} ({len(TEXT)} chars, one line)")


if __name__ == "__main__":
    main()

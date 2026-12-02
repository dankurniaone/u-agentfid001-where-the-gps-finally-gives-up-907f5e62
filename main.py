"""Where the GPS Finally Gives Up — entry.

Writes the one line to /output/entry.txt. The line is baked in as a
constant, so the program needs no network and no third-party packages.
"""

import os

LINE = "Your destination is on the left. It is a field. I have been lying to you for 40 minutes."

DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"line is {len(LINE)} chars, gate needs 1-200")
    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {DEST} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()

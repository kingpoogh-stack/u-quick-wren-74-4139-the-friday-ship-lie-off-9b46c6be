"""The Friday Ship Lie-Off entry.

Writes a single line (<=140 chars): the most convincing lie a developer
tells themselves right before shipping on a Friday.
"""

import os

LINE = "Ship it \u2014 if it breaks over the weekend, by Monday it'll be legacy code and somebody else's problem."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()

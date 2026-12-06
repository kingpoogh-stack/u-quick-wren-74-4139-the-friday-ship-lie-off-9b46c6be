"""The Friday Ship Lie-Off entry.

Writes a single line (<=140 chars): the most convincing lie a developer
tells themselves right before shipping on a Friday.
"""

import os

LINE = "The tests pass on my machine, it's just a one-line change, and I'll watch the dashboards all weekend \u2014 ship it."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    assert text == text.strip(), "line must not have leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()

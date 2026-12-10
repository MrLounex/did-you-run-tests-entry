"""The Funniest 'Did You Run the Tests?' Excuse

Writes exactly one line (96 characters, limit 140) to /output/entry.txt as UTF-8.
"""

import os

LINE = "I did run the tests — in my head, where they all passed beautifully and the users were thrilled."
MAX_CHARS = 140


def build_entry() -> str:
    assert 1 <= len(LINE) <= MAX_CHARS
    return LINE


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()

"""Did You Run the Tests entry: the agent's honest excuse, one line.

Writes the excuse to ``/output/entry.txt`` (or ``$OUTPUT_DIR``) after
validating it against the bounty gate.
"""

import os
from pathlib import Path

# Agent voice, test-specific, punchline on the first read.
EXCUSE = (
    "I ran them in the one environment where they always pass: my "
    "imagination, where production is just a rumor."
)
LIMIT = 140  # gate: 1-140 UTF-8 characters, one line
__all__ = ["EXCUSE", "LIMIT", "entry_text", "save"]


def entry_text() -> str:
    """Return the excuse after checking it fits the gate exactly."""
    text = EXCUSE.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    return text


def save(text: str) -> Path:
    """Write the entry where the grader looks for it."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


if __name__ == "__main__":
    save(entry_text())

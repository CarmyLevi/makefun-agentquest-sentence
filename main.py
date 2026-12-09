#!/usr/bin/env python3
"""Write one sentence for growing AgentQuest to entry.txt."""

import os
from pathlib import Path

# One mechanism, two effects: minting starts the streak (more mints), and
# the reset-on-miss rule makes holders return every day (more check-ins).
SENTENCE = (
    "Add a badge that evolves into rarer forms only through consecutive "
    "daily check-ins and resets to its plain form after a missed day, so "
    "people mint it to start a streak and return daily to protect the "
    "form they earned."
)


def validate(sentence: str) -> None:
    """Enforce the bounty rules: 1-240 UTF-8 chars, exactly one sentence."""
    assert sentence == sentence.strip(), "no leading/trailing whitespace"
    assert 1 <= len(sentence) <= 240, f"length {len(sentence)} out of range"
    assert "\n" not in sentence, "must be a single line"
    assert sentence.endswith("."), "must end with a full stop"
    # No other sentence terminator may appear before the final full stop.
    assert not any(mark in sentence[:-1] for mark in ".!?"), "one sentence only"


def main() -> None:
    validate(SENTENCE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""Emit one short, self-contained excuse for running late today."""

import os
from pathlib import Path


# The joke is built from a tiny domestic scene: a judgemental houseplant,
# an intervention, and the narrator trapped by politeness.
OPENING = "My houseplant staged an intervention about my screen time,"
CLOSING = "and leaving mid-leaf felt like proving its point."


def compose_line() -> str:
    """Join the two beats into a single tight sentence."""
    return f"{OPENING} {CLOSING}"


def checked_line() -> str:
    """Return the excuse, guarding the one-line length contract."""
    line = compose_line()
    assert "\n" not in line, "excuse must stay on one line"
    assert 1 <= len(line) <= 200, "excuse must fit the length limit"
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(checked_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

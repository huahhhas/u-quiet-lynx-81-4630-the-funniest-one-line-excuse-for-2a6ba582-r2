"""Snooze excuse entry: emit the one-liner the house judge will read."""

from pathlib import Path

EXCUSE = "I didn't hit snooze, I filed a nine-minute restraining order against today."


def emit() -> None:
    assert 1 <= len(EXCUSE) <= 120 and "\n" not in EXCUSE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()

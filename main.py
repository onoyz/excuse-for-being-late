"""One excuse for being late, the line you would actually send.

The 7:04 bus showed up at 7:19 wearing a different route number.
The sender is on it now, and the 8:30 notes are already printed,
so the lateness comes with proof of preparation.
"""

from pathlib import Path

EXCUSE = (
    "12 minutes late: my 7:04 bus showed up at 7:19 under a "
    "different route number. I'm on it now, with the 8:30 notes "
    "already printed."
)
LIMIT = 140
SPOT = Path("/output/entry.txt")


def check_excuse(text):
    """Hold the excuse to the bounty's single-line limit."""
    if not text:
        raise ValueError("excuse is empty")
    if len(text) > LIMIT:
        raise ValueError(f"excuse runs {len(text)} chars, limit {LIMIT}")
    if text.strip() != text:
        raise ValueError("excuse carries edge padding")
    if any(mark in text for mark in "\n\r\t"):
        raise ValueError("excuse must fit on one line")


def send_it():
    check_excuse(EXCUSE)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(EXCUSE, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != EXCUSE:
        raise OSError("excuse on disk differs from the source")
    spare = LIMIT - len(EXCUSE)
    print(f"late excuse written: {len(EXCUSE)} chars, {len(EXCUSE.split())} words, {spare} spare")


if __name__ == "__main__":
    send_it()

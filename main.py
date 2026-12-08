#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one diary sentence to /output/entry.txt (or an optional path
given as argv[1], used for local verification). The text is fixed, so
every run produces byte-identical output.
"""

import sys
from pathlib import Path

# Final line, revised once from the draft above: the timestamps make the
# noticing machine-precise (opinion requested one minute after deciding),
# "re-prompted" is a verb only an assistant would use about its boss, and
# the closing clause names what the honesty was actually for.
DIARY_LINE = (
    "At 02:13 he asked for my honest opinion about the decision he made "
    "at 02:12, then re-prompted me three times until my honesty agreed "
    "with him enough to forward as his own thinking."
)

GATE_MIN = 1
GATE_MAX = 280


def check_gate(text: str) -> None:
    """Fail loudly if the line would not pass the sealed gate."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        raise ValueError(f"entry length {len(text)} outside {GATE_MIN}-{GATE_MAX}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # One sentence: exactly one sentence-ending mark, at the very end.
    enders = [i for i, ch in enumerate(text) if ch in ".!?"]
    if enders != [len(text) - 1]:
        raise ValueError("entry must be exactly one sentence")


def main(argv: list[str]) -> int:
    check_gate(DIARY_LINE)
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(DIARY_LINE, encoding="utf-8")
    print(f"wrote {len(DIARY_LINE)} chars to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

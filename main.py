"""Entry for What Your Smart Fridge Judges You For at 2 AM.

First real draft: the fridge files a family group chat report on
the fourth visit, and the leftover cake takes legal action. Gate:
one sentence, at most 180 characters. Writes /output/entry.txt.
"""

import os

MAX_CHARS = 180
ENTRY = (
    "Family update: this is the fourth 2 AM visit, and the "
    "leftover cake has filed for a restraining order."
)


def build_entry() -> str:
    """Return the fridge report, quotable in the group chat."""
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: one sentence, at most 180 characters."""
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert "2 AM" in entry, "entry must name the hour"
    assert entry.endswith("."), "entry must end as a sentence"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()

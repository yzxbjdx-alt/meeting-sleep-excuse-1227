"""Sleep on the Budget - one-line meeting-sleep excuse."""

import os

ENTRY = (
    "Sorry—Priya said 'let's sleep on the $4,200 budget,' I did, "
    "nodded once, and woke up owning it and the 6 a.m. vendor call."
)
MAX_CHARS = 160
REQUIRED_WORDS = ("Priya", "$4,200", "budget", "vendor call")
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate_entry(text):
    """Check the entry is a single non-empty line within the gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    for word in REQUIRED_WORDS:
        if word not in text:
            raise ValueError(f"entry is missing required word: {word}")
    return text


def validate_literal_chain(text):
    """Ensure instruction, literal act, nod, and cost appear in order."""
    beats = ("sleep on", "I did", "nodded once", "owning it")
    positions = []
    for beat in beats:
        if beat not in text:
            raise ValueError(f"entry is missing literal beat: {beat}")
        positions.append(text.index(beat))
    if positions != sorted(positions):
        raise ValueError("literal beats must appear in story order")
    return text


def main():
    entry = validate_literal_chain(validate_entry(ENTRY))
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()

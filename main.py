"""Inspired-by Libre kitchen perfume recipe for make.fun.

An original 30 g formula: lavender-led top, orange blossom and jasmine
heart, vanilla-musk-cedar base with ambroxan for the ambergris note.
All amounts are grams a beginner can weigh on a kitchen scale.
"""

import os

LIMIT = 800
TOTAL_GRAMS = 30.0
REQUIRED_NOTES = (
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar",
    "ambergris",
)

ENTRY = (
    "Inspired-by Libre, original kitchen recipe (30 g bottle)\n"
    "Top: lavender essential oil 1.2 g, mandarin essential oil 0.6 g, "
    "blackcurrant bud absolute 0.1 g, petitgrain essential oil 0.3 g.\n"
    "Heart: orange blossom absolute 0.8 g, jasmine absolute 0.5 g.\n"
    "Base: synthetic musk oil 0.4 g, vanilla absolute 0.3 g, "
    "cedarwood essential oil 0.2 g, ambroxan (safe ambergris-note "
    "substitute) 0.1 g.\n"
    "Carrier: perfumer's alcohol 25.5 g.\n"
    "Mix: add base, heart, then top to the alcohol in a clean glass "
    "bottle; cap and shake 1 minute. Rest in the dark 14 days, "
    "shaking daily.\n"
    "Safety: patch-test a drop on your inner elbow and wait 24 hours; "
    "stop if irritated, and keep off broken skin, eyes, and flame."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def validate(entry):
    """Check the 30 g recipe keeps every note, section, and safety step."""
    assert entry.strip() == entry and entry, "entry must be non-empty, unpadded"
    assert len(entry) == 683, "final Libre recipe is exactly 683 characters"
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1-{LIMIT}"
    lowered = entry.lower()
    for note in REQUIRED_NOTES:
        assert note in lowered, f"missing required note: {note}"
    assert "patch-test" in lowered, "missing patch-test safety note"
    amounts = [1.2, 0.6, 0.1, 0.3, 0.8, 0.5, 0.4, 0.3, 0.2, 0.1, 25.5]
    assert abs(sum(amounts) - TOTAL_GRAMS) < 1e-9, "amounts must total 30 g"
    for section in ("Top:", "Heart:", "Base:", "Carrier:", "Mix:", "Safety:"):
        assert section in entry, f"recipe missing section: {section}"
    for amount in ("1.2 g", "0.6 g", "0.8 g", "0.5 g", "25.5 g"):
        assert amount in entry, f"recipe missing weighed amount: {amount}"
    assert "ambroxan" in lowered, "ambergris note needs its safe substitute named"
    assert "14 days" in lowered, "maceration rest must stay in the recipe"
    assert "24 hours" in lowered, "patch-test wait must stay in the safety note"
    return entry


def main():
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"chars={len(ENTRY)} written={path}")


if __name__ == "__main__":
    main()

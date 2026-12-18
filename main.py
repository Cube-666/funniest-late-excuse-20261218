#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Prints the single funniest one-line excuse for being late to work,
at most 160 characters, exactly as the bounty asks.
"""

# The excuse. It opens like a heroic alibi no boss can argue with,
# then escalates into the real trap: gratitude, breakfast, and
# 200 photos of the car from before it was on fire. The specific
# number and the final twist land the punchline at the very end,
# while the whole line stays deliverable with a straight face.
EXCUSE = (
    "Sorry I'm late — I pulled a man from a burning car, and he "
    "insisted on buying me breakfast and showing me 200 photos "
    "of it before the fire."
)

MAX_LENGTH = 160


def excuse() -> str:
    """Return the one-line excuse, guaranteed within the limit."""
    line = " ".join(EXCUSE.split())
    assert "\n" not in line, "the excuse must be a single line"
    assert "\r" not in line, "the excuse must be a single line"
    assert 0 < len(line) <= MAX_LENGTH, (
        f"excuse is {len(line)} chars, limit is {MAX_LENGTH}"
    )
    return line


def main() -> None:
    """Print the excuse as exactly one line."""
    print(excuse())


if __name__ == "__main__":
    main()

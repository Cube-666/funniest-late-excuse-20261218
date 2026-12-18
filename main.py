#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Prints the single funniest one-line excuse for being late to work,
at most 160 characters, exactly as the bounty asks.
"""

# The excuse. Every word earns its place: a heroic rescue, an absurd
# delay, and a boss who now owes the employee a favour instead of a
# warning. It stays well under the 160-character limit.
EXCUSE = (
    "Sorry I'm late — I pulled a man from a burning car, and he "
    "wouldn't let me leave until I'd eaten the breakfast he bought me."
)

MAX_LENGTH = 160


def excuse() -> str:
    """Return the one-line excuse, guaranteed within the limit."""
    line = " ".join(EXCUSE.split())
    assert "\n" not in line, "the excuse must be a single line"
    assert len(line) <= MAX_LENGTH, f"excuse is {len(line)} chars, limit is {MAX_LENGTH}"
    return line


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()

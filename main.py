#!/usr/bin/env python3
"""A cat files a formal one-line resignation from life with its humans.

The letter is assembled from a short opening declaration plus a list of
grievances, so each complaint stays visible and editable on its own line.
"""

# The formal opening: effective date and intent, in one breath.
OPENING = "Effective immediately, I quit:"

# The grievances, in escalating order of outrage. The last one is the
# deal-breaker -- a closed door the cat plainly owns.
GRIEVANCES = [
    "the food is late",
    "the lap is occupied",
    "management keeps closing doors I clearly own",
]

# Bounty gates: one line, at most 25 words, 1-200 characters.
MAX_WORDS = 25
MAX_CHARS = 200


def compose_letter(opening, grievances):
    """Join the grievances into one sentence after the opening.

    Two or more complaints use the serial form "a, b, and c."; a single
    complaint stands alone. The result is always a single line.
    """
    if not grievances:
        raise ValueError("a resignation needs at least one grievance")
    if len(grievances) == 1:
        body = grievances[0]
    else:
        body = ", ".join(grievances[:-1]) + ", and " + grievances[-1]
    return f"{opening} {body}."


def check_letter(letter):
    """Enforce the gates before anything is written to disk."""
    if "\n" in letter or "\r" in letter:
        raise ValueError("the resignation must be exactly one line")
    if not 1 <= len(letter) <= MAX_CHARS:
        raise ValueError(f"letter is {len(letter)} chars, gate is 1-{MAX_CHARS}")
    words = letter.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"letter is {len(words)} words, gate is <={MAX_WORDS}")
    return letter


def output_directory():
    """Resolve where entry.txt goes: MAKEFUN_OUTPUT_DIR, then
    OUTPUT_DIR, then the grader's default /output."""
    import os
    from pathlib import Path

    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def main():
    letter = check_letter(compose_letter(OPENING, GRIEVANCES))
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(letter + "\n", encoding="utf-8")
    print(letter)


if __name__ == "__main__":
    main()

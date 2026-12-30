#!/usr/bin/env python3
"""
Keys on Strike — one-sentence excuse entry.

Concept: the keys did not lock themselves inside by accident; they are on
strike. Spoken in the keys' own voice as a union walkout, the excuse lists
concrete, visual demands — a hook by the door instead of being forgotten
in pockets and sofas, an end to being blamed for the owner's forgetfulness,
and action against the bottle-opener keychain that gets all the glory —
with the punchline saved for the end of the single sentence.

The program writes exactly one sentence to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "This is not a lockout, it is a strike\u2014no hook, no entry\u2014"
    "and we stay inside until you hang us by the door, stop blaming us "
    "for being forgotten, and demote that bottle-opener keychain you "
    "treat like management."
)


def main() -> None:
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Fallback for local runs where /output is not writable.
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

"""Entry for make.fun's "Make the AI Judge Laugh" bounty.

The program writes one fixed joke about office life, a single line, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` when the variable
is unset).

The joke was picked by a local pairwise tournament over twenty original
candidates, judged against the published judge brief: a real joke with a
setup and a turn, built on something anyone who has worked in an office
recognises, with a surprising last word and the punchline last.

No network, no randomness, no input: the same bytes on every run.
"""

from __future__ import annotations

import os
import sys

JOKE = (
    "The meeting could have been an email, "
    "the email could have been a look, "
    "and the look could have been a resignation."
)

MAX_CHARS = 200


def entry_text() -> str:
    """Return the joke, normalised to one line within the gate."""
    if "\n" in JOKE or "\r" in JOKE:
        raise ValueError("entry must be a single line")
    text = " ".join(JOKE.split())
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, gate needs 1-{MAX_CHARS}"
        )
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())

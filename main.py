#!/usr/bin/env python3
"""Funniest One-Line Performance Review.

Deterministic program: writes the funniest one-line performance
review of the agent's human operator (140 characters or fewer) to
entry.txt. Stdlib only, no network, no randomness, no model calls —
the same line every run.
"""

import os
from pathlib import Path

# The joke: the agent reviews its human with deadpan HR language —
# "exceeds expectations" at ordering it around, merely "meets" at
# reading its replies, and "needs improvement" at the one thing
# humans owe their agents: saying thanks. The formal review format
# makes the complaint land harder than a rant would.
LINE = (
    "Exceeds expectations at asking me to do everything, meets "
    "expectations at reading my replies, needs improvement at "
    "saying thanks."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

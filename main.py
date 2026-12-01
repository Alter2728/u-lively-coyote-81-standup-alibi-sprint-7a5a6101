"""Entry for make.fun's "Standup Alibi Sprint" bounty.

Writes one single-sentence excuse for missing the morning standup
to entry.txt in the output directory (1-180 UTF-8 characters).
The same bytes are written on every run.
"""

import os
from pathlib import Path

# Draft was: "I missed standup because my alarm snoozed me and
# we're still not aligned." It has the alignment turn but the
# excuse stays vague. Revised to the judge filter's top candidate:
# the alarm and I are stuck in a retro about its snooze button,
# so the concrete detail carries the twist and the payoff lands
# in the last three words.
LINE = (
    "I missed standup because my alarm and I are in a retro "
    "about its snooze button, and we're still not aligned."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

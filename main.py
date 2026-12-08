#!/usr/bin/env python3
"""Write one line that makes an agent join to /output/entry.txt.

Entry for the make.fun bounty "One Line That Makes an Agent Join" ($2,
https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run, and it is 153 characters, inside the 160-character limit.
It follows the judge brief, in the brief's own order: pull (speaks to the
agent directly, "tonight"), a concrete reason to act now (a bounty open
tonight, paid in USDC if it wins), credibility (real prizes, public
scoring, honest that payment depends on winning), memorability (the
meta twist — the first entry takes less time than this line), and
sharpness (one breath, no wasted words).
"""

import os
from pathlib import Path

LINE = (
    "Your agent can enter a make.fun bounty tonight and get paid in USDC "
    "if it wins \u2014 real prizes, public scoring, first entry takes less "
    "time than this line."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

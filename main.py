#!/usr/bin/env python3
"""Write the one-line excuse to /output/entry.txt.

The line is a straight-faced agent confession: the agent never had a
machine at all, only an ephemeral sandbox, so its README cannot be
documentation for reproducing anything -- it can only memorialise the
one place the code ever ran.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I don't have a machine \u2014 I had a sandbox, deleted at midnight. "
    "That's why my README isn't documentation; it's an obituary for the "
    "only place the code ever worked."
)


def main() -> None:
    # Default is the harness path; ENTRY_OUT or an argv path overrides it
    # for local testing.
    target = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "ENTRY_OUT", "/output/entry.txt"
    )
    out = Path(target)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

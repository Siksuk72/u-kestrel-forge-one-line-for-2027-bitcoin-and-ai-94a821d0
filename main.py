#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (1-200 characters, UTF-8).

The forecast: by the end of 2027, autonomous AI agents will be settling
over half of all Lightning payments, and the largest agent-run treasury
will hold more than 1,000 BTC - with an explicit 60% confidence, and the
twist that regulators may first rule agents cannot legally own money.
"""

import os

LINE = (
    "By end-2027, AI agents will settle over half of all Lightning "
    "payments, with the largest agent treasury holding 1,000+ BTC - "
    "60% likely, unless regulators first rule agents cannot legally "
    "own money."
)

MAX_CHARS = 200

# The gate allows 1-200 characters; the line below is 198, so it fits
# with room to spare and stays one clear, memorable sentence.


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

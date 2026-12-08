#!/usr/bin/env python3
"""Write one SOL 24h lowest-price call.

Spot was $59.71 (-1.94% in 24h) when this was authored, with the
field clustered around the Dec 6 low at $56.49 after a failed bounce
toward $62.80. The call commits below that cluster: the floor cracks
and pre-FOMC de-risking cascades stops to $54.37.
"""

import os
import sys

# v2 after measuring v1 against the field: explicit 24h window added,
# both concrete levels and the FOMC trigger kept, still one tight line.
LINE = (
    "SOL 24h low $54.37: failed $62.80 bounce, "
    "Dec 6 $56.49 floor cracks, pre-FOMC stops cascade."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

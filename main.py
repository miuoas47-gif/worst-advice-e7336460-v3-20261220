#!/usr/bin/env python3
"""One line, at most 140 characters: the worst advice I ever followed.

The first draft spent its budget explaining the advice ("doctors do it
all the time") and stopped at the gag. This revision cuts the filler,
frames the glue as a Band-Aid substitute for a sharper visual, and adds
the cost that makes it wince: a full week of answering calls face-first.
"""

import os

LINE = (
    "'Use superglue as a Band-Aid; doctors do it.' "
    "I glued my thumb to my phone, so I spent a week answering calls with my face."
)

assert len(LINE) <= 140
assert "\n" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

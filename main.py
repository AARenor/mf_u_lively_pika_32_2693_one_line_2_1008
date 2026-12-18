"""Write one short make.fun entry text to entry.txt."""

import os
import sys
from pathlib import Path

TEXT = "Snooze writes your late note in plain words. You pick the reason, it adds the time and sends it. No dashboards, no streaks. It also remembers what you said last week, so you don't tell the same story twice."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        out_dir = os.environ["OUTPUT_DIR"]
    else:
        out_dir = "/output"
    dest = Path(out_dir)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()

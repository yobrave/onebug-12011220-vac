"""Stage the robot vacuum dating bio for judging."""

import json
import os
import sys
from pathlib import Path

BOUND = 160
HERE = Path(__file__).resolve().parent


def run():
    text = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    checks = (len(text) > 0, len(text) <= BOUND, text.isascii())
    if not all(checks):
        print(json.dumps({"verdict": "REJECT", "length": len(text)}))
        sys.exit(1)
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(text + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"verdict": "ACCEPT", "label": "vacuum dating bio",
                      "length": len(text), "destination": str(dest)}))


if __name__ == "__main__":
    run()

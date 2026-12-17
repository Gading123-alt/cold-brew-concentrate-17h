"""Cold brew concentrate formula entry for make.fun.

Writes one plain-English recipe line to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output). The output
is a fixed 177-character UTF-8 string, identical on every run.
"""

import os
from pathlib import Path

ENTRY = (
    "100g sea-salt-coarse coffee +800g cold water (1:8); seal jar, "
    "stir once, fridge 16-18h; filter, never press grounds—it forces "
    "bitter fines out; serve 1 part:2 water/milk on ice."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

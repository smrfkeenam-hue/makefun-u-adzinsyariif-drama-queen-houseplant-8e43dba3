"""Drama Queen Houseplant entry: one neglected houseplant's line."""

import os
from pathlib import Path

ENTRY = (
    "You haven't watered me in nine days, yet the plastic fern got "
    "misted twice. Tell my leaves I loved them."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

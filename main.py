"""One line about robots quietly taking over everyday life."""

import os
from pathlib import Path

LINE = (
    "My video doorbell greets the delivery driver by name, rates my "
    "porch plants, and last Tuesday told a salesman 'we're not "
    "interested' before I reached the door — I just live here now."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    os.chmod(out_dir / "entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

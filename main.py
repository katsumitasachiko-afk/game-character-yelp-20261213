"""Write the deterministic game character Yelp review."""

import os
from pathlib import Path


ENTRY = "★★★★★ Reloads every failed pickpocket. Ten fingers, zero convictions. Would steal again. —Your rogue"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()

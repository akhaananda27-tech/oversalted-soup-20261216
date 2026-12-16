#!/usr/bin/env python3
"""Save the Oversalted Soup — make.fun text entry (dilute, bulk, rebalance)."""
import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    text = (here / "line.txt").read_text(encoding="utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or (here / "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text, end="" if text.endswith("\n") else "\n")


if __name__ == "__main__":
    main()

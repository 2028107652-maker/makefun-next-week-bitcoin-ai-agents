#!/usr/bin/env python3
"""Write the one-line entry for make.fun to output/entry.txt."""
from pathlib import Path

ENTRY = "Next week Bitcoin steadies above $48,239 after breaking below $50,000 while AI agents quietly take over the dip-buying, turning the crash into their busiest week yet."

def main():
    output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()

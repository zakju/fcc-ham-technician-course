#!/usr/bin/env python3
"""Download the three official pool diagrams (T-1, T-2, T-3) into pool/figures/.

The diagrams are public domain, published by the NCVEC Question Pool Committee.
Usage:  python build/fetch_figures.py
"""
import sys
import urllib.request
from pathlib import Path

BASE = "https://ncvec.org/downloads/TECH_2026/Technician%20Diagram%20T{n}.jpg"
OUT = Path(__file__).resolve().parent.parent / "pool" / "figures"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for n in (1, 2, 3):
        url, dest = BASE.format(n=n), OUT / f"T-{n}.jpg"
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                data = r.read()
        except OSError as e:
            print(f"Could not download {url}: {e}", file=sys.stderr)
            return 1
        dest.write_bytes(data)
        print(f"Saved {dest.relative_to(OUT.parent.parent)} ({len(data) // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

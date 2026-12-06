#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry: writes the one-liner to /output/entry.txt.
The line is a single sentence; the script only writes it out, nothing more."""
from pathlib import Path

LINE = "The boss fight is done — unfortunately it's fighting us: every time we fix the last bug, it respawns two more with better loot."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")

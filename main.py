"""Write the four-line game pitch entry."""
import os
from pathlib import Path

ENTRY = 'Name: Echo Cartographer\nHook: You map a pitch-black cave by shouting, and each echo paints the walls for three seconds before darkness returns.\nCore loop: Shout, memorize the glowing ledges, then leap and climb before they fade, choosing when to risk another revealing cry.\nWhy replay: Caves, creatures and echo tools change every run, so your memory and nerve are tested in new ways each time.' + "\n"

def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

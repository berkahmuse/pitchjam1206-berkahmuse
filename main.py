"""Write the four-line game pitch entry.

Pass 2: sharpened hook, concrete first-30-seconds loop, and named
run-to-run changes so replayability is shown, not promised.
Verified: deterministic four-line pitch, rerun byte-identical.
Gate: UTF-8 entry.txt within 800 characters and 120 words.
"""
import os
from pathlib import Path

ENTRY = 'Name: Echo Cartographer\nHook: You map a pitch-black cave by shouting, and every echo paints the walls in light for three seconds before the darkness swallows them again.\nCore loop: In the first 30 seconds you shout, memorize the glowing ledges and traps, then leap and climb before they fade, deciding whether one more cry is worth waking what sleeps below.\nWhy replay: Each run generates a new cave, new creatures drawn to your voice, and new echo tools like a whisper, a drum or a choir, so memory, nerve and timing combine differently every descent.' + "\n"

def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Make waveform files for the site.

Run this after adding new MP3s to the sounds folder:
    python3 make_peaks.py

For every sounds/NAME.mp3 it writes sounds/NAME.peaks.json, a tiny file
(a few KB) with the waveform outline and the length of the piece. The site
uses it to draw the waveform instantly, however long the piece is.
Needs ffmpeg (https://ffmpeg.org). Add --force to redo existing ones.
"""
import array, json, pathlib, subprocess, sys

BARS = 600      # detail of the outline
RATE = 4000     # analysis sample rate, plenty for an outline

here = pathlib.Path(__file__).resolve().parent / "sounds"
force = "--force" in sys.argv

for mp3 in sorted(here.glob("*.mp3")):
    out = mp3.with_suffix(".peaks.json")
    if out.exists() and not force:
        continue
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(mp3), "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-"],
        check=True, capture_output=True).stdout
    data = array.array("h", raw[: len(raw) // 2 * 2])
    n = len(data)
    step = max(1, n // BARS)
    peaks = [max((abs(x) for x in data[b * step:(b + 1) * step]), default=0) for b in range(min(BARS, n))]
    top = max(peaks) or 1
    out.write_text(json.dumps({
        "duration": round(n / RATE, 2),
        "peaks": [round(p / top, 3) for p in peaks],
    }))
    print(f"made {out.name}  ({n / RATE / 60:.1f} min)")

print("done")

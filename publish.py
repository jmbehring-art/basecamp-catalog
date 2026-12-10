"""catalog.json aus source.json erzeugen: nur Camps, deren Bilder vollständig sind.

Aufruf: python publish.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
src = json.loads((ROOT / "source.json").read_text(encoding="utf-8"))
ready, waiting = [], []
for r in src["regions"]:
    files = ["camp.jpg", "board.jpg"] + [f"{t['id']}.png" for t in r["tasks"]]
    missing = [f for f in files if not (ROOT / "regions" / r["id"] / f).exists()]
    (waiting if missing else ready).append((r, missing))
keys = {k for r, _ in ready for k in [f"start:{r['id']}", *[t["id"] for t in r["tasks"]]]}
out = {"version": src["version"], "regions": [r for r, _ in ready], "story": {k: v for k, v in src["story"].items() if k in keys}, "events": src.get("events", [])}
(ROOT / "catalog.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("veröffentlicht:", [r["id"] for r, _ in ready])
for r, m in waiting:
    print("wartet auf Bilder:", r["id"], len(m), "fehlen")

"""catalog.json aus source.json erzeugen: nur Camps, deren Bilder vollständig sind.

Aufruf: python publish.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
src = json.loads((ROOT / "source.json").read_text(encoding="utf-8"))
ready, waiting = [], []
for r in src["regions"]:
    files = [ROOT / "regions" / r["id"] / f for f in ["camp.jpg", "board.jpg"] + [f"{t['id']}.png" for t in r["tasks"]]]
    if r.get("artifact"):
        files += [ROOT / "items" / r["artifact"] / f"{lv}.png" for lv in range(1, 9)]
    missing = [f for f in files if not f.exists()]
    (waiting if missing else ready).append((r, missing))
keys = {k for r, _ in ready for k in [f"start:{r['id']}", f"visit:{r['id']}", *[t["id"] for t in r["tasks"]]]}
used = {r.get("artifact") for r, _ in ready}
out = {"version": src["version"], "chains": [c for c in src.get("chains", []) if c["id"] in used], "regions": [r for r, _ in ready], "story": {k: v for k, v in src["story"].items() if k in keys}, "events": src.get("events", []), "people": src.get("people", {}), "album": [pg for pg in src.get("album", []) if all((ROOT / "album" / pg["id"] / f"{i + 1}.png").exists() for i in range(len(pg["stickers"])))]}
(ROOT / "catalog.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("veröffentlicht:", [r["id"] for r, _ in ready])
for r, m in waiting:
    print("wartet auf Bilder:", r["id"], len(m), "fehlen")

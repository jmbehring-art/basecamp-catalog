"""Lokale Übersicht aller Merge-Ketten: chains.html (nicht veröffentlicht)."""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT.parent / 'basecamp'
src = (APP / 'src/game/data.ts').read_text(encoding='utf-8')
chains = []
for m in re.finditer(r"C\('(\w+)', '([^']*)', '(#[0-9a-fA-F]+)', \[(.*?)\]\),\n", src):
    items = re.findall(r"\['([^']*)', '([^']*)'\]", m.group(4))
    chains.append(dict(id=m.group(1), title=m.group(2), color=m.group(3), items=[dict(name=a, icon=b) for a, b in items], base=f'../basecamp/public/items/{m.group(1)}'))
srcj = json.loads((ROOT / 'source.json').read_text(encoding='utf-8'))
season = {r['artifact']: r.get('season', 1) for r in srcj['regions'] if r.get('artifact')}
camp = {r['artifact']: r['title'] for r in srcj['regions'] if r.get('artifact')}
camp.update({'finds': 'Regenwald', 'art_desert': 'Wüste'})
season.update({'finds': 1, 'art_desert': 1})
for c in srcj['chains']:
    chains.append(dict(c, base=f'items/{c["id"]}'))
groups = {}
for c in chains:
    key = 'Ausrüstung' if c['id'] not in season else f"Funde Season {season[c['id']]}"
    groups.setdefault(key, []).append(c)
order = ['Ausrüstung'] + sorted([k for k in groups if k != 'Ausrüstung'])
parts = []
for g in order:
    parts.append(f'<h2>{html.escape(g)}</h2>')
    for c in groups[g]:
        label = c['title'] + (f" · {camp[c['id']]}" if c['id'] in camp else '')
        cells = []
        for i, it in enumerate(c['items'], 1):
            img = (ROOT / c['base'] / f'{i}.png')
            pic = f'<img src="{c["base"]}/{i}.png" alt="">' if img.exists() else f'<span class="emo">{it["icon"]}</span>'
            cells.append(f'<div class="it" style="--c:{c["color"]}"><div class="pic">{pic}<b>{i}</b></div><small>{it["icon"]} {html.escape(it["name"])}</small></div>')
        parts.append(f'<div class="ch"><h3>{html.escape(label)}</h3><div class="row">{"".join(cells)}</div></div>')
page = ('<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Basecamp Merge-Ketten</title><style>'
        'body{font-family:sans-serif;background:#1f2b24;color:#f4efe2;margin:16px}h2{color:#f2c14e;margin-top:30px}h3{margin:14px 0 6px;font-size:1rem}'
        '.row{display:grid;grid-template-columns:repeat(8,minmax(80px,1fr));gap:8px}.it{text-align:center}.pic{position:relative;aspect-ratio:1;border-radius:10px;background:rgba(255,255,255,.08);border:2px solid var(--c);display:grid;place-items:center}'
        '.pic img{width:88%;height:88%;object-fit:contain}.pic b{position:absolute;right:5px;bottom:2px;font-size:.75rem}.emo{font-size:2rem}small{display:block;font-size:.72rem;margin-top:3px;opacity:.9}'
        '</style></head><body><h1>Basecamp – alle Merge-Ketten</h1>' + ''.join(parts) + '</body></html>')
(ROOT / 'chains.html').write_text(page, encoding='utf-8')
print(len(chains), 'Ketten')

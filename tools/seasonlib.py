"""Gemeinsame Logik zum Eintragen einer Season in source.json und zum Schreiben der Bild-Prompts."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CH = ['power', 'rope', 'nav', 'shelter', 'water', 'food']
POS = [(0.27, 0.78, 0.34), (0.56, 0.86, 0.26), (0.82, 0.72, 0.22), (0.62, 0.62, 0.34), (0.2, 0.94, 0.3), (0.45, 0.52, 0.3)]


def add(camps, season, base, people, portraits, md, title):
    p = ROOT / 'source.json'
    d = json.loads(p.read_text(encoding='utf-8'))
    ids = {r['id'] for r in d['regions']}
    task_ids = {t['id'] for r in d['regions'] for t in r['tasks']}
    for n, c in enumerate(camps):
        if c['id'] in ids:
            continue
        b = base + n
        tasks = []
        for i, (tid, ttitle) in enumerate(c['tasks']):
            assert tid not in task_ids, tid
            task_ids.add(tid)
            x, y, w = POS[i]
            tasks.append({'id': tid, 'title': ttitle, 'cost': b + 6 * i, 'x': x, 'y': y, 'w': w})
        cid, ctitle, color, items = c['chain']
        d['regions'].append({'id': c['id'], 'title': c['title'], 'intro': c['intro'], 'outro': c['outro'], 'chains': CH + [cid], 'tasks': tasks, 'artifact': cid, 'museum': c['museum'], 'minApp': '0.20.0', 'season': season})
        d['chains'].append({'id': cid, 'title': ctitle, 'color': color, 'items': [{'name': a, 'icon': b2} for a, b2 in items]})
        for k, lines in c['story'].items():
            assert len(lines) >= 2, (c['id'], k)
            d['story'][f"start:{c['id']}" if k == 'start' else k] = [{'who': w, 'text': t} for w, t in lines]
        d['story'][f"visit:{c['id']}"] = [{'who': c['visit'][0], 'text': c['visit'][1]}]
    d.setdefault('people', {}).update(people)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding='utf-8')
    prompts(camps, portraits, md, title)
    print(len(d['regions']), 'Camps')


def portrait(desc):
    return f'A friendly portrait bust for a cosy hand-painted casual mobile game, matching existing round character portraits: {desc}, seen from the chest up, facing the viewer. Soft painterly game art with clean shapes, gentle cel shading, warm light. Plain flat solid background in pure bright magenta (#ff00ff), a colour that appears nowhere in the objects, no gradient, no shadow. No text, no letters, no border, no frame. Square format 1:1.'


def prompts(camps, portraits, md, title):
    out = [f'# Bilder: {title} (Basecamp)', '', 'Pro Camp vier Bilder wie in Season 1 und 2.', '']
    if portraits:
        out += ['## Porträts', '']
        for name, desc in portraits:
            out += [f'{name} (people/{name.lower()}.png)', '```', portrait(desc), '```', '']
    for c in camps:
        i = c['img']
        p = i['parts']
        f = i['finds']
        out += [f"## {c['title']} ({c['id']})", '', '1. Lagerszene – camp.jpg', '```',
                f"A cosy hand-painted illustration for a casual mobile merge game about a modern expedition, portrait format 2:3, showing {i['scene']}. The open ground in the lower two thirds is empty and flat so that buildings can be placed there later: no tents, no buildings, no vehicles, no people, no animals. Seen from slightly above like a stage set. Soft painterly game art with clean shapes, gentle cel shading, palette of {i['pal']}. No text, no letters, no logo, no signs, no border, no frame.", '```', '',
                '2. Spielbrett – board.jpg', '```',
                f"A seamless-looking background texture for the game board of a casual mobile merge game, portrait format 2:3, showing {i['board']}. Calm and even with low contrast so that game pieces stay clearly visible on top, no large objects, no paths, no people, no animals. Soft painterly game art with gentle shading, palette of {i['pal']}. No text, no letters, no logo, no border, no frame.", '```', '',
                '3. Bauteile (6 Stück)', '```',
                f"A sprite sheet for a cosy hand-painted casual mobile merge game about a modern expedition, matching a camp in this setting: {i['scene'].split(',')[0]}. Six separate objects arranged in a neat grid of 2 rows and 3 columns with generous empty space between them, every object complete and not touching any other or the edge. Top row from left to right: {p[0]}; {p[1]}; {p[2]}. Bottom row from left to right: {p[3]}; {p[4]}; {p[5]}. Each object seen from the front and slightly above. Soft painterly game art with clean shapes, gentle cel shading, warm light from the upper left, palette of {i['pal']}. Plain flat solid background in pure bright magenta (#ff00ff), a colour that appears nowhere in the objects, no gradient, no shadows, no floor, no people. No text, no letters, no numbers, no labels, no grid lines, no border, no frame. Landscape format 3:2.", '```', '',
                '4. Funde (8 Stufen)', '```',
                f"A sprite sheet for a cosy hand-painted casual mobile merge game about a modern expedition, showing eight {i['ftheme']} as one merge chain from a small simple find to a precious masterpiece. Eight separate objects arranged in a neat grid of 2 rows and 4 columns with generous empty space between them, every object complete, centred in its cell and not touching any other or the edge. Top row from left to right: {f[0]}; {f[1]}; {f[2]}; {f[3]}. Bottom row from left to right: {f[4]}; {f[5]}; {f[6]}; {f[7]}. Each object is a single clear game item icon seen from the front, bold readable shapes, the later items look increasingly precious and detailed. Soft painterly game art with clean shapes, gentle cel shading, warm light from the upper left. Plain flat solid background in pure bright magenta (#ff00ff), a colour that appears nowhere in the objects, no gradient, no shadows, no floor, no people. No text, no letters, no numbers, no labels, no grid lines, no border, no frame. Landscape format 2:1.", '```', '']
    (ROOT / md).write_text('\n'.join(out), encoding='utf-8')

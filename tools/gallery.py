"""Fertig gebaute Camps als Bilder rendern und gallery.html erzeugen."""
import json
import re
import html
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT.parent / 'basecamp'


def builtin():
    src = (APP / 'src/game/data.ts').read_text(encoding='utf-8')
    out = []
    for m in re.finditer(r"id: '(\w+)',\s*title: '([^']*)',[\s\S]*?tasks: \[([\s\S]*?)\n    \]", src):
        tasks = [dict(id=a, title=b, x=float(x), y=float(y), w=float(w)) for a, b, x, y, w in re.findall(r"\{ id: '(\w+)', title: '([^']*)', cost: \d+, x: ([\d.]+), y: ([\d.]+), w: ([\d.]+) \}", m.group(3))]
        out.append(dict(id=m.group(1), title=m.group(2), tasks=tasks, base=APP / 'public/regions' / m.group(1)))
    return out


def render(r, dst):
    im = Image.open(r['base'] / 'camp.jpg').convert('RGBA').resize((848, 1264))
    W, H = im.size
    for t in sorted(r['tasks'], key=lambda t: t['y']):
        p = Image.open(r['base'] / f"{t['id']}.png").convert('RGBA')
        pw = int(t['w'] * W)
        ph = int(p.height * pw / p.width)
        im.alpha_composite(p.resize((pw, ph)), (int(t['x'] * W - pw / 2), int(t['y'] * H - ph)))
    im.convert('RGB').resize((W // 2, H // 2)).save(dst, quality=85)


def main():
    cat = json.loads((ROOT / 'catalog.json').read_text(encoding='utf-8'))
    regions = builtin() + [dict(r, base=ROOT / 'regions' / r['id']) for r in cat['regions']]
    (ROOT / 'gallery').mkdir(exist_ok=True)
    cards = []
    for i, r in enumerate(regions, 1):
        render(r, ROOT / 'gallery' / f"{r['id']}.jpg")
        names = ', '.join(t['title'] for t in r['tasks'])
        cards.append(f'<div class="c"><h2>{i}. {html.escape(r["title"])}</h2><img src="gallery/{r["id"]}.jpg" alt=""><p>{html.escape(names)}</p></div>')
    page = '<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Basecamp Galerie</title><style>body{font-family:sans-serif;background:#1f2b24;color:#f4efe2;margin:12px}.c{margin:0 0 28px}h2{font-size:1.05rem;color:#f2c14e}img{width:100%;max-width:424px;border-radius:12px;border:3px solid #f2c230}p{font-size:.8rem;opacity:.8}</style></head><body><h1>Fertige Camps</h1>' + ''.join(cards) + '</body></html>'
    (ROOT / 'gallery.html').write_text(page, encoding='utf-8')
    print(len(regions), 'Camps')


main()

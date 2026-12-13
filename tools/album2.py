import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PAGES = [
    {
        'id': 'sea', 'title': 'Meerestiere', 'unlock': 10, 'prize': {'coins': 200, 'gems': 2},
        'stickers': [('Seeotter', 1), ('Seelöwe', 1), ('Mantarochen', 2), ('Laternenfisch', 2), ('Silberfisch-Schwarm', 1), ('Schlittenhund Kompass', 2), ('Delfin', 1), ('Leuchtqualle', 2), ('Pottwal', 3)],
        'prompt': 'a playful sea otter floating on its back in kelp; a sea lion resting on a rock by the sea; a big manta ray gliding through blue water; a small deep sea lantern fish with a glowing light on its head; a shimmering school of silver fish around a shipwreck; a fluffy husky sled dog with a red harness on snow; a smiling dolphin jumping out of the waves; a softly glowing blue jellyfish in dark water; a huge sperm whale swimming in the deep blue sea',
    },
    {
        'id': 'deep', 'title': 'Unter Wasser', 'unlock': 13, 'prize': {'coins': 250, 'gems': 3},
        'stickers': [('Hafen-Leuchtturm', 1), ('Schiffswrack', 1), ('Tangwald', 1), ('Eisbrecher', 2), ('Bucht der Lichter', 2), ('Grottentor', 2), ('Unterwasservulkan', 2), ('Palast von Thalassa', 3), ('Helenes Station', 3)],
        'prompt': 'a red and white lighthouse at a small colourful harbour; an old wooden shipwreck on the sandy sea floor; a sunlit kelp forest under water; a red icebreaker ship between ice floes; a beach at night with glowing blue waves; an ancient stone gate with spiral carvings in an underwater grotto; an underwater volcano with glowing lava cracks; a white palace with a golden dome in a sunken city under water; a cosy underwater research station made of round domes with warm lit windows',
    },
    {
        'id': 'helene', 'title': 'Helenes Welt', 'unlock': 16, 'prize': {'coins': 300, 'gems': 4},
        'stickers': [('Viktor', 1), ('Helene', 2), ('Mini-U-Boot', 1), ('Roter Schal', 2), ('Kompass der Geschwister', 3), ('Taucherhelm', 1), ('Kinderfoto', 3), ('Helenes Tagebuch', 2), ('Erdbeeren', 1)],
        'prompt': 'Viktor, a tall man in his fifties with a grey stubble beard and a dark brown leather jacket, smiling; Helene, a cheerful older woman with curly silver hair, a blue jacket and a long red knitted scarf; a small round yellow mini submarine with a big window; a long red knitted scarf with tassels; an old brass compass engraved with two little stars; a shiny brass diving helmet with round windows; an old faded photo of a little girl and a little boy laughing on a beach, in a cosy cartoon style; an old leather diary tied with a ribbon, without readable writing; a bowl of fresh strawberries under a glass dome with green leaves',
    },
]


def prompt(p: dict) -> str:
    items = p['prompt'].split('; ')
    rows = [items[0:3], items[3:6], items[6:9]]
    return (
        'A sheet of nine collectible stickers for a cosy hand-painted casual mobile game about a modern expedition, arranged in a neat grid of 3 rows and 3 columns with generous empty space between them, every sticker complete and not touching any other or the edge. '
        'Each sticker is a rounded square picture with a thick white sticker border and a small colourful scene inside. '
        f"Top row from left to right: {'; '.join(rows[0])}. Middle row from left to right: {'; '.join(rows[1])}. Bottom row from left to right: {'; '.join(rows[2])}. "
        'All stickers in the same friendly cartoon style with soft painterly shading, warm light and clean shapes. '
        'Plain flat solid background in pure bright magenta (#ff00ff) around the stickers, a colour that appears nowhere in the stickers, no gradient, no shadows. '
        'No text, no letters, no numbers, no labels, no grid lines, no frame around the sheet. Square format 1:1.'
    )


def add() -> None:
    src = ROOT / 'source.json'
    data = json.loads(src.read_text(encoding='utf-8'))
    have = {p['id'] for p in data['album']}
    for p in PAGES:
        folder = ROOT / 'album' / p['id']
        if p['id'] in have or not all((folder / f'{i}.png').exists() for i in range(1, 10)):
            continue
        data['album'].append({
            'id': p['id'], 'title': p['title'], 'unlock': p['unlock'], 'prize': p['prize'],
            'stickers': [{'id': f"{p['id']}{i + 1}", 'name': n, 'rare': r} for i, (n, r) in enumerate(p['stickers'])],
        })
        print('Seite aufgenommen:', p['title'])
    src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) > 1 and sys.argv[1] == 'prompts':
        for p in PAGES:
            print(f"## Album: {p['title']} ({p['id']})\n\n```\n{prompt(p)}\n```\n")
    else:
        add()

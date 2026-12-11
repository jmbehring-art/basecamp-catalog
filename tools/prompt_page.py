"""Prompt-Dateien als Handy-Seite mit Kopierknöpfen ausgeben: prompts.html"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
parts = []
for md in ['BILDER_CAMPS.md', 'BILDER_SEASON2.md', 'BILDER_SEASON3.md', 'BILDER_SEASON4.md', 'BILDER_SEASON5.md', 'BILDER_SEASON6.md']:
    text = (ROOT / md).read_text(encoding='utf-8')
    head = ''
    sub = ''
    for block in re.split(r'(```.*?```)', text, flags=re.S):
        if block.startswith('```'):
            body = block.strip('`').strip()
            parts.append(f'<div class="p"><b>{html.escape(head)} – {html.escape(sub)}</b><textarea readonly>{html.escape(body)}</textarea><button onclick="c(this)">Kopieren</button></div>')
        else:
            for line in block.splitlines():
                if line.startswith('## '):
                    head = line[3:].strip()
                    parts.append(f'<h2>{html.escape(head)}</h2>')
                elif line.startswith('# '):
                    parts.append(f'<h1>{html.escape(line[2:].strip())}</h1>')
                elif line.strip():
                    sub = line.strip().lstrip('#').strip()
page = f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Basecamp Prompts</title>
<style>body{{font-family:sans-serif;margin:12px;background:#1f2b24;color:#f4efe2}}h1{{font-size:1.2rem}}h2{{font-size:1.05rem;margin-top:28px;color:#f2c14e}}.p{{background:#2b3a2f;border-radius:10px;padding:10px;margin:10px 0}}textarea{{width:100%;height:90px;margin:6px 0;font-size:.75rem}}button{{width:100%;padding:12px;font-size:1rem;border:0;border-radius:8px;background:#e8743b;color:#fff}}button.ok{{background:#2f7a55}}</style></head><body>
{"".join(parts)}
<script>function c(b){{const t=b.previousElementSibling;navigator.clipboard.writeText(t.value).then(()=>{{b.textContent='Kopiert ✓';b.classList.add('ok')}},()=>{{t.select();document.execCommand('copy');b.textContent='Kopiert ✓'}})}}</script></body></html>'''
(ROOT / 'prompts.html').write_text(page, encoding='utf-8')
print(page.count('class="p"'), 'Prompts')

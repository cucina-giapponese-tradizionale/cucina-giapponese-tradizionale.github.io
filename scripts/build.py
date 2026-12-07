"""Generate the static blog using only Python's standard library."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://cucina-giapponese-tradizionale.github.io'
recipes = json.loads((ROOT / 'data/recipes.json').read_text())
e = escape

def shell(title, description, body, prefix='', path=''):
    return f'''<!doctype html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} · Cucina giapponese tradizionale</title><meta name="description" content="{e(description)}">
<meta name="theme-color" content="#faf8f3"><link rel="canonical" href="{BASE}/{path}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}"><meta property="og:type" content="website"><meta property="og:locale" content="it_IT"><meta property="og:url" content="{BASE}/{path}">
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}assets/style.css"><script defer src="{prefix}assets/site.js"></script></head>
<body><a class="skip" href="#contenuto">Vai al contenuto</a><header class="site-header"><div class="wrap header-inner"><a class="brand" href="{prefix or './'}" aria-label="Cucina giapponese tradizionale — pagina iniziale"><span class="brand-mark" aria-hidden="true"></span><span>CUCINA GIAPPONESE<br>TRADIZIONALE</span></a><nav aria-label="Principale"><a class="nav-link" href="{prefix or './'}">Ricette</a></nav></div></header>
<main id="contenuto" class="wrap">{body}</main><footer><div class="wrap footer-inner"><span>Cucina giapponese tradizionale</span><a href="{prefix or './'}">Tutte le ricette ↑</a></div></footer></body></html>'''

cards = ''
for r in recipes:
    cards += f'''<li class="card"><a href="ricette/{r['slug']}/"><div class="card-photo"><img src="assets/images/{r['cover']}" alt="{e(r['cover_alt'])}" width="960" height="1280"><span class="photo-label">In preparazione</span></div><div class="card-meta">{e(r['subtitle'])}</div><h2>{e(r['title'])}</h2><p>{e(r['description'])}</p><span class="read">Leggi la ricetta →</span></a></li>'''
home = f'''<section class="intro"><p class="eyebrow">Il ricettario</p><h1>La cucina giapponese,<br>passo dopo passo.</h1><p>Ingredienti, preparazioni e foto dalla cucina.</p></section><section aria-label="Ricette"><div class="section-label"><span>Tutte le ricette</span><span>{len(recipes):02d} ricette</span></div><ul class="cards">{cards}</ul></section>'''
(ROOT / 'index.html').write_text(shell('Ricette', 'Ricette di cucina giapponese con ingredienti, passaggi e fotografie.', home))

for r in recipes:
    ingredients = ''.join(f'<li><span class="quantity">{e(q)}</span>{e(name)}</li>' for q, name in r['ingredients'])
    steps = ''
    for step in r['steps']:
        photos = ''
        for photo in step['photos']:
            name, alt, *caption = photo
            photos += f'<figure><a href="../../assets/images/{name}" aria-label="Apri la foto: {e(alt)}"><img src="../../assets/images/{name}" alt="{e(alt)}" loading="lazy" width="960" height="1280"></a>'
            if caption:
                photos += f'<figcaption>{e(caption[0])}</figcaption>'
            photos += '</figure>'
        photos = f'<div class="photos {"single" if len(step["photos"]) == 1 else ""}">{photos}</div>' if photos else ''
        steps += f'<li class="step"><h3>{e(step["title"])}</h3><p>{e(step["text"])}</p>{photos}</li>'
    other = next(x for x in recipes if x['slug'] != r['slug'])
    body = f'''<a class="back" href="../../">← Tutte le ricette</a><article><header class="recipe-header"><p class="eyebrow">{e(r['subtitle'])}</p><h1>{e(r['title'])}</h1><p class="description">{e(r['description'])}</p><div class="recipe-tools"><span class="time">{e(r['time'])}</span><button class="print" data-print hidden>Stampa la ricetta</button></div><p class="time-note">{e(r['note'])}</p></header><div class="recipe-grid"><aside class="ingredients" aria-labelledby="ingredienti"><h2 id="ingredienti">Ingredienti</h2><ul>{ingredients}</ul></aside><section aria-labelledby="preparazione"><h2 id="preparazione">Preparazione</h2><ol class="steps">{steps}</ol><div class="related">Dal ricettario · <a href="../{other['slug']}/">{e(other['title'])} →</a></div></section></div></article>'''
    dest = ROOT / 'ricette' / r['slug']
    dest.mkdir(parents=True, exist_ok=True)
    (dest / 'index.html').write_text(shell(r['title'], r['description'], body, '../../', f"ricette/{r['slug']}/"))

(ROOT / '404.html').write_text(shell('Pagina non trovata', 'La pagina richiesta non esiste.', '<section class="not-found"><p class="eyebrow">404</p><h1>Pagina non trovata.</h1><a href="/">Torna alle ricette →</a></section>', '/'))
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{BASE}/{p}</loc></url>' for p in [''] + [f"ricette/{r['slug']}/" for r in recipes]) + '</urlset>\n')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
print(f'Generated homepage, {len(recipes)} recipes, 404 and sitemap.')

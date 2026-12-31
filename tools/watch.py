"""python3 tools/watch.py: makes film/<NAME>.html, one plain watch page a film, from tools/films.json and studio.html's header and footer.
The film, its story, and Open in the editor."""
import json, re, html, shutil
from pathlib import Path
root = Path(__file__).parent.parent; films = json.loads((root / 'tools/films.json').read_text('utf8')); studio = (root / 'studio.html').read_text('utf8')
top = studio[studio.index('<aside class="xs-strip"'):studio.index('<main>')].replace(' aria-current="page"', ''); foot = studio[studio.index('<footer'):]
links = studio[studio.index('<meta name="theme-color"'):studio.index('</head>')]
e = lambda s: html.escape(s, quote=True)
out = root / 'film'; shutil.rmtree(out, ignore_errors=True); out.mkdir()
names = list(films)
for n, f in films.items():
    t = f['title']; about = f['story'] or (f'{t}: a parody from the bMovies studios.' if f['parody'] else f'{t}: a house original from the bMovies studios.')
    if len(about) > 155: about = about[:about.rfind(' ', 0, 152)].rstrip(' ,.') + '…'
    same = [m for m in names if films[m]['parody'] == f['parody'] and films[m]['video']]; i = same.index(n) if n in same else -1; more = [m for m in (same[i + 1:] + same[:max(i, 0)]) if m != n][:4]
    play = f'<video class="wt-play" controls playsinline preload="metadata" poster="{e(f["poster"])}" src="{e(f["video"])}">Your browser can’t play this film.</video>' if f['video'] else f'<div class="wt-none"><img src="{e(f["poster"])}" width="300" height="450" alt="{e(t)} poster"><p>This one hasn’t been filmed yet.</p></div>'
    edit = f'<div class="xs-ctas"><a class="xs-btn xs-gold" href="https://studio.bmoviesx.com/open.html?film={n}">Open in the editor</a></div><p class="wt-say">You get your own copy: every shot, the narration and the music, on a timeline.</p>' if f['editor'] else ''
    owner = '<div class="wt-owner"><p><b>This is an unofficial parody.</b> The people who own these characters didn’t make it or approve it.</p><p><b>Are they yours?</b> We’d like to make this one with you. <a href="https://x.com/bMoviesX">Talk to us</a></p></div>' if f['parody'] else ''
    rail = ''.join(f'<a href="/film/{m}"><img src="{e(films[m]["poster"])}" width="300" height="450" alt="" loading="lazy"><b>{e(films[m]["title"])}</b></a>' for m in more)
    card = '<meta property="og:image" content="https://bmoviesx.com/og-image-v2.jpg">\n<meta name="twitter:card" content="summary_large_image">' if f['parody'] else f'<meta property="og:image" content="https://bmoviesx.com{e(f["poster"])}">\n<meta property="og:image:alt" content="{e(t)} poster">\n<meta name="twitter:card" content="summary">' # a parody gets no card of its own
    (out / f'{n}.html').write_text(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(t)} · bMoviesX</title>
<meta name="description" content="{e(about)}">
{'<meta name="robots" content="noindex">' if f["parody"] or not f["video"] else f'<link rel="canonical" href="https://bmoviesx.com/film/{n}">'}
<meta property="og:type" content="video.movie">
<meta property="og:url" content="https://bmoviesx.com/film/{n}">
<meta property="og:site_name" content="bMoviesX">
<meta property="og:title" content="{e(t)}">
<meta property="og:description" content="{e(about)}">
{card}
{links}</head>
<body>
{top}<main class="wt xs-wrap">
{play}
<div class="wt-about"><p class="wt-kind">{"Parody" if f["parody"] else "House original"}</p><h1>{e(t)}</h1>{f"<p class='wt-story'>{e(f['story'])}</p>" if f["story"] else ""}{edit}{owner}</div>
<section class="wt-more"><h2>More to watch</h2><div>{rail}</div></section>
</main>
{foot}''', 'utf8')
print(len(films), 'pages')

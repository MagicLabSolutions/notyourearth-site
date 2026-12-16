#!/usr/bin/env python3
"""Builds notyourearth.com: one page in each language of src/text.json, the 404 page and the sitemap.
The built files are committed, and deploy.sh publishes them. Run: python3 build.py"""
import hashlib, html, json, re
from pathlib import Path

ROOT = Path(__file__).parent
SITE, STUDIO = "https://notyourearth.com", "https://www.magiclabsolutions.com"
TEXT = json.loads((ROOT / "src/text.json").read_text())
PATHS = {"en": "/", "pt-BR": "/pt-BR/"}
NAMES = {"en": "English", "pt-BR": "Português"}
LOCALES = {"en": "en_US", "pt-BR": "pt_BR"}
SHARE = {"en": "share-en-7f17b74ee6.jpg", "pt-BR": "share-pt-BR-07d1c44830.jpg"}
FOLLOW = [("YouTube", "https://www.youtube.com/@notyourearthgame"), ("TikTok", "https://www.tiktok.com/@notyourearthgame"),
          ("Instagram", "https://www.instagram.com/notyourearthgame/")]
CSS = "/assets/site.css?v=" + hashlib.sha256((ROOT / "assets/site.css").read_bytes()).hexdigest()[:10]
SCRIPT = (ROOT / "src/page.js").read_text()
e = html.escape


def stamped(page):
    """Every picture and video asked for with a few letters of what is in it, so that a new one is never the old one a browser kept."""
    def mark(m):
        return f"{m[0]}?v={hashlib.sha256((ROOT / m[0].lstrip('/')).read_bytes()).hexdigest()[:8]}"
    return re.sub(r"/assets/(?:img/(?!share-)|video/)[\w.-]+\.(?:webp|png|jpg|mp4)", mark, page)


def picture(wide, tall, alt, lazy=True):
    how = 'loading="lazy"' if lazy else 'fetchpriority="high"'
    return (f'<picture><source media="(max-aspect-ratio: 1/1)" srcset="/assets/img/{tall}.webp" width="1080" height="1920">'
            f'<img src="/assets/img/{wide}.webp" width="2560" height="1440" {how} alt="{e(alt)}"></picture>')


def head(lang, title, description):
    url = SITE + PATHS[lang]
    share = f"{SITE}/assets/img/{SHARE[lang]}"
    data = {"@context": "https://schema.org", "@type": "VideoGame", "name": "Not Your Earth", "description": description,
            "image": f"{SITE}/assets/img/hero.webp", "url": url, "gamePlatform": ["iPhone", "iPad", "Apple Vision Pro"],
            "sameAs": [u for _, u in FOLLOW],
            "trailer": {"@type": "VideoObject", "name": "Not Your Earth — " + TEXT[lang]["trailer_h"], "description": description, "uploadDate": "2026-12-16T23:00:00+01:00",
                        "duration": "PT41S", "thumbnailUrl": f"{SITE}/assets/img/teaser.webp", "contentUrl": f"{SITE}/assets/video/teaser.mp4"}, "author": {"@type": "Organization", "name": "Magic Lab Solutions", "url": STUDIO}}
    return f'''<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}"><meta name="theme-color" content="#05060a">
  <link rel="canonical" href="{url}">
  {"".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in PATHS.items())}<link rel="alternate" hreflang="x-default" href="{SITE}/">
  <link rel="icon" href="/assets/img/icon.webp"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
  <link rel="stylesheet" href="{CSS}">
  <meta property="og:type" content="website"><meta property="og:site_name" content="Not Your Earth"><meta property="og:locale" content="{LOCALES[lang]}">
  <meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}"><meta property="og:url" content="{url}">
  <meta property="og:image" content="{share}"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(title)}">
  <meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(description)}"><meta name="twitter:image" content="{share}">
  <script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>
  <script>document.documentElement.classList.add('js')</script>'''


def footer(c, lang):
    at = STUDIO + ("" if lang == "en" else "/" + lang)
    return (f'<footer class="wrap"><p>{e(c["real"])}<br>{e(c["legal"])}</p><p>© 2026 <a href="{at}/">Magic Lab Solutions</a> · '
            f'<a href="{at}/contact/">{e(c["contact"])}</a> · <a href="{at}/privacy-policy/">{e(c["privacy"])}</a> · '
            f'<a href="{at}/terms-of-use/">{e(c["terms"])}</a></p></footer>')


def page(lang):
    c = TEXT[lang]
    figures = "".join(
        f'<figure id="world-{w["id"]}" role="tabpanel" aria-labelledby="tab-{w["id"]}"{" class=on" if not n else ""}>'
        f'<img src="/assets/img/{w["id"]}.webp" width="1920" height="1080" loading="lazy" alt="{e(w["alt"])}" style="object-position:{w["pos"]}">'
        f'<figcaption><strong>{e(w["name"])}</strong>{e(w["text"])}</figcaption></figure>' for n, w in enumerate(c["worlds"]))
    tabs = "".join(
        f'<button type="button" role="tab" id="tab-{w["id"]}" aria-controls="world-{w["id"]}" aria-selected="{"false" if n else "true"}"'
        f'{" tabindex=-1" if n else ""}>{e(w["name"])}</button>' for n, w in enumerate(c["worlds"]))
    kinds = "".join(f'<li class="reveal"><img src="/assets/img/animal-{k}.webp" width="480" height="360" loading="lazy" alt=""><span>{e(n)}</span></li>' for k, n in c["kinds"])
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  {head(lang, "Not Your Earth — " + c["line"], c["lede"])}
</head>
<body>
  <a class="skip" href="#main">{e(c["skip"])}</a>
  <header class="top"><a class="brand" href="{STUDIO}/">magic lab<span>✳&#xFE0E;</span></a>
    <nav><a class="wide-only" href="#worlds">{e(c["nav_worlds"])}</a><a href="#follow">{e(c["nav_follow"])}</a>
      <details class="lang"><summary>{lang}</summary><div>{"".join(f'<a lang="{l}" hreflang="{l}" href="{p}">{NAMES[l]}</a>' for l, p in PATHS.items())}</div></details></nav></header>
  <main id="main">
    <section class="hero">
      {picture("hero", "hero-tall", c["hero_alt"], lazy=False)}
      <div class="hero-copy"><div class="hero-title"><p class="kicker">{e(c["status"])}</p><h1 lang="en">Not<br>Your<br>Earth</h1><p class="line">{e(c["line"])}</p></div><p class="lede">{e(c["lede"])}</p>
        <p class="actions"><a class="button" href="#teaser">{e(c["cta"])}</a><a class="text-link" href="#worlds">{e(c["cta2"])}</a></p></div>
    </section>

    <section class="teaser" id="teaser"><h2 class="wrap reveal">{e(c["trailer_h"])}</h2>
      <div class="player"><video controls playsinline preload="none" poster="/assets/img/teaser.webp" aria-label="{e(c["trailer_h"])}">
        <source src="/assets/video/teaser-tall.mp4" type="video/mp4" media="(max-aspect-ratio: 1/1)"><source src="/assets/video/teaser.mp4" type="video/mp4"></video>
        <button type="button" aria-label="{e(c["trailer_play"])}">{picture("teaser", "teaser-tall", c["trailer_alt"])}<span aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5.2v13.6a1 1 0 0 0 1.5.86l11.3-6.8a1 1 0 0 0 0-1.72L9.5 4.34A1 1 0 0 0 8 5.2z"/></svg></span></button></div>
    </section>

    <section class="story">
      {picture("dawn", "dawn-tall", "")}
      <div class="story-copy reveal"><h2>{e(c["story_h"])}</h2>{"".join(f"<p>{e(p)}</p>" for p in c["story"])}</div>
    </section>

    <section class="rex gate">
      {picture("gate", "gate-tall", c["gate_alt"])}
      <div class="rex-copy reveal"><h2>{e(c["gate_h"])}</h2><p class="lede">{e(c["gate_p"])}</p></div>
    </section>

    <section class="worlds" id="worlds">
      <div class="wrap reveal"><h2>{e(c["tour_h"])}</h2><p class="lede">{e(c["tour_p"])}</p></div>
      <div class="stage">{figures}</div>
      <div class="tabs" role="tablist" aria-label="{e(c["tour_label"])}">{tabs}</div>
    </section>

    <section class="seat">
      <img src="/assets/img/jump.webp" width="1920" height="1080" loading="lazy" alt="{e(c["seat_alt"])}">
      <div class="wrap reveal"><h2>{e(c["seat_h"])}</h2><p class="lede">{e(c["seat_p"])}</p></div>
    </section>

    <section class="rex">
      {picture("rex", "rex-tall", c["rex_alt"])}
      <div class="rex-copy reveal"><h2>{e(c["rex_h"])}</h2><p class="lede">{e(c["rex_p"])}</p></div>
    </section>

    <section class="fight">
      <img src="/assets/img/raptors.webp" width="1920" height="1080" loading="lazy" alt="{e(c["fight_alt"])}">
      <div class="reveal"><h2>{e(c["fight_h"])}</h2><p class="lede">{e(c["fight_p"])}</p></div>
    </section>

    <section class="kinds wrap">
      <div class="reveal"><h2>{e(c["kinds_h"])}</h2><p class="lede">{e(c["kinds_p"])}</p></div>
      <ul>{kinds}</ul>
    </section>

    <section class="live wrap"><h2 class="reveal">{e(c["live_h"])}</h2>
      <dl>{"".join(f'<div class="reveal"><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in c["live"])}</dl></section>

    <section class="end" id="follow">
      {picture("eclipse", "eclipse-tall", c["end_alt"])}
      <div class="end-copy reveal"><h2>{e(c["end_h"])}</h2><p class="lede">{e(c["end_p"])}</p>
        <p class="actions">{"".join(f'<a class="button" href="{u}" rel="noopener">{n}</a>' for n, u in FOLLOW)}</p></div>
    </section>
  </main>
  {footer(c, lang)}
  <script>
{SCRIPT}  </script>
</body>
</html>
'''


def missing():
    c = TEXT["en"]
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Not Your Earth</title>
<meta name="robots" content="noindex"><link rel="icon" href="/assets/img/icon.webp"><link rel="stylesheet" href="{CSS}"></head>
<body><main class="end" style="min-height:100svh">{picture("eclipse", "eclipse-tall", "")}
<div class="end-copy"><h1 class="line">{e(c["missing"])}</h1><p class="lede" lang="pt-BR">{e(TEXT["pt-BR"]["missing"])}</p><p class="actions"><a class="button" href="/">Not Your Earth</a></p></div></main></body></html>
'''


for lang, path in PATHS.items():
    out = ROOT / path.strip("/") / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(stamped(page(lang)))
(ROOT / "404.html").write_text(stamped(missing()))
links = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{p}"/>' for l, p in PATHS.items())
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + "".join(f"<url><loc>{SITE}{p}</loc>{links}</url>\n" for p in PATHS.values()) + "</urlset>\n")
print("built", ", ".join(PATHS.values()), "404, sitemap")

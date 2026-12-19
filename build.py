#!/usr/bin/env python3
"""Builds the Gooove docs site (GitHub Pages, plain static HTML).

    python3 build.py

Every page exists in Vietnamese (site root) and English (/en/). Content lives
in content.py; this file only lays it out. Links are relative, so the site
works at https://<user>.github.io/Gooove-docs/ and on a custom domain alike.
"""

from pathlib import Path

import content as C

ROOT = Path(__file__).resolve().parent
SITE = "https://tuandiep98.github.io/Gooove-docs/"

PAGES = ["home", "privacy", "terms", "support", "account-deletion"]


def path_of(page: str, lang: str) -> str:
    """The page's folder, relative to the site root, with a trailing slash."""
    prefix = "" if lang == "vi" else "en/"
    return prefix if page == "home" else f"{prefix}{page}/"


def rel(from_page: str, from_lang: str, to: str) -> str:
    """A link from one page to a site path, relative."""
    depth = path_of(from_page, from_lang).count("/")
    return "../" * depth + to or "./"


def layout(page: str, lang: str) -> str:
    t = C.UI[lang]
    data = C.PAGES[page][lang]
    other = "en" if lang == "vi" else "vi"
    here = path_of(page, lang)
    up = lambda to: rel(page, lang, to)  # noqa: E731
    nav = "".join(
        f'<a href="{up(path_of(p, lang))}"'
        + (' aria-current="page"' if p == page else "")
        + f">{t['nav'][p]}</a>"
        for p in PAGES[1:]
    )
    footer_links = " ".join(
        f'<a href="{up(path_of(p, lang))}">{t["nav"][p]}</a>' for p in PAGES[1:]
    )
    alternates = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{SITE}{path_of(page, l)}">'
        for l, code in (("vi", "vi"), ("en", "en"))
    ) + f'<link rel="alternate" hreflang="x-default" href="{SITE}{path_of(page, "vi")}">'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{data['title']}</title>
<meta name="description" content="{data['description']}">
<link rel="canonical" href="{SITE}{here}">
{alternates}
<meta property="og:title" content="{data['title']}">
<meta property="og:description" content="{data['description']}">
<meta property="og:image" content="{SITE}assets/icon-192.png">
<meta name="theme-color" content="#1ba34a">
<link rel="icon" href="{up('assets/favicon.png')}" type="image/png">
<link rel="apple-touch-icon" href="{up('assets/apple-touch-icon.png')}">
<link rel="stylesheet" href="{up('assets/site.css')}">
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="top-in">
  <a class="brand" href="{up(path_of('home', lang))}"><img src="{up('assets/icon-192.png')}" alt="" width="34" height="34">Gooove</a>
  <nav class="nav" aria-label="{t['nav_label']}">{nav}<a class="lang" href="{up(path_of(page, other))}" hreflang="{other}" lang="{other}">{t['switch']}</a></nav>
</div></header>
{data['body'](up)}
<footer><div class="foot">
  <div><strong>Gooove</strong><small>{t['tagline']}</small><small>© 2026 {C.OPERATOR[lang]}</small></div>
  <nav aria-label="{t['footer_label']}">{footer_links} <a href="mailto:{C.EMAIL}">{C.EMAIL}</a></nav>
</div></footer>
</body>
</html>
"""


def main() -> None:
    for page in PAGES:
        for lang in ("vi", "en"):
            out = ROOT / path_of(page, lang) / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(layout(page, lang), encoding="utf-8")
            print(out.relative_to(ROOT))
    (ROOT / "404.html").write_text(C.NOT_FOUND, encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")


if __name__ == "__main__":
    main()

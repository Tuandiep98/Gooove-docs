# Gooove docs

Public pages for the Gooove app, served by GitHub Pages:
<https://tuandiep98.github.io/Gooove-docs/>

| Page | Vietnamese | English |
|---|---|---|
| Home | `/` | `/en/` |
| Privacy Policy | `/privacy/` | `/en/privacy/` |
| Terms of Use | `/terms/` | `/en/terms/` |
| Support | `/support/` | `/en/support/` |
| Account deletion | `/account-deletion/` | `/en/account-deletion/` |

Plain static HTML, no build step on the server. Edit `content.py` (the
words) or `build.py` (the layout), then run `python3 build.py` and commit the
generated `index.html` files with it. `assets/site.css` is the one
stylesheet; fonts are Be Vietnam Pro (SIL OFL, `assets/fonts/OFL.txt`),
self-hosted so the pages make no third-party requests.

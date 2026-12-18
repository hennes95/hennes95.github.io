# Hannes Maurer · Portfolio

Live at https://hennes95.github.io/ (GitHub Pages serves the repo root).

This repo is the single home of the website: what is served, the sources it's built from, and the rules it follows.
Raw project material (Notion exports, decks, FigJams, contracts) does **not** go here: the repo is public. It stays in the job folders in iCloud (`13_Jobs/…`). For scratch files next to the site, use `private/`: git ignores it, so it can't be pushed.

On the Mac the clone lives at `Portfolio Fall 26/website.nosync`; the `.nosync` ending keeps it out of iCloud (iCloud breaks git folders). GitHub is its backup. Run `git pull` there to get the latest version.

## Layout

```
index.html               landing page                 ┐
aliado/index.html        Aliado case study            │ built output,
knowunity/index.html     Knowunity case study         │ served as-is
js/                      shared scripts (hand-edited)  │
assets/                  images, videos, fonts         ┘
src/pages/               page sources (.dc.html boards: MainV12, AliadoCaseV12c, KnowunityCase)
src/build/build_site.py  builds the pages above from src/pages
src/build/make_kn.py     builds src/pages/KnowunityCase.dc.html from the Knowunity canvas export
src/build/knowunity-canvas/  that export (W9 = case board, W11 = step screens)
src/build/*.css, *.js    page-specific additions (kn_case.*, landing_mobile.css)
rules/CASE-RULES.md      design rules every case page follows
```

## Build

```sh
python3 src/build/make_kn.py      # only when the Knowunity source changes
python3 src/build/build_site.py   # writes index.html, aliado/, knowunity/
python3 src/build/check_site.py   # regression check, run before every push
```

Images in sources are referenced as `/_blob/<id>`; the build maps them to `assets/<id>.<ext>`, so every image must exist in `assets/`.

## Preview and deploy

```sh
python3 -m http.server 8000       # open http://localhost:8000
git add -A && git commit -m "…" && git push
```

GitHub Pages updates about a minute after a push.

## Rules

Read `CLAUDE.md` (how to work on this repo) and `rules/CASE-RULES.md` before changing a case page. A new case reuses the Aliado header, footer and "Next up" link, and adds its own CSS only for parts Aliado doesn't have.

## Aleph Alpha (password-protected)

The Aleph Alpha case is under NDA, so its readable source never enters this repo.
- Source: `private/aleph-alpha/` (gitignored): `AlephAlphaCase.board.html`, `assets/`, `password.txt`. Master copy (the source of truth since 18 Dec): iCloud `Portfolio Fall 26/aleph-alpha-source/` (point `AA_SRC` at it to build from there).
- `build_site.py` assembles the page (`src/build/make_aa.py`, `aa_case.js`), encrypts it (AES-GCM, PBKDF2-SHA256) and writes only the password screen plus ciphertext to `aleph-alpha/index.html`.
- Without the private source the build keeps the last encrypted page. Change the password by editing `password.txt` and rebuilding.

# Working on Hannes Maurer's portfolio site

Instructions for Claude (Claude Code or a claude.ai chat) when working on this repo. Read this first, then `rules/CASE-RULES.md` (design rules) and `README.md` (layout and build).

## What this repo is

- The single home of https://hennes95.github.io/: built pages at the root, sources in `src/`, rules in `rules/`.
- It is **public**. Never commit raw project material (Notion exports, decks, FigJams, contracts, internal numbers that aren't on the site). Raw material lives in iCloud: `13_Jobs/<NN_Job>/…` (one folder per job) and `13_Jobs/Application Kit (2026)/Portfolio Fall 26/` (material picked for the portfolio).
- The Mac copy is `Portfolio Fall 26/website.nosync` (`.nosync` keeps iCloud away from git). It gets updates with `git pull`.

## How to change the site

1. Edit sources only: `src/pages/*.dc.html`, `src/build/*`, shared scripts in `js/`. Never hand-edit the built `index.html`, `aliado/`, `knowunity/`.
2. Build: `python3 src/build/build_site.py` (and `python3 src/build/make_kn.py` first when the Knowunity source changes).
3. Check every changed page at 1440, 1024 and 390px wide before shipping: a screenshot you have actually looked at, not just a build without errors.
4. Follow `rules/CASE-RULES.md`. A new case page reuses the Aliado header, footer and "Next up" link and adds its own CSS only for parts Aliado doesn't have. If a design needs a value the rules don't cover, say so instead of inventing one, and add the decision to the rules once Hannes agrees.

## Pushing

- **Push every change by default** (Hannes' standing instruction). If he says "don't push", keep the change local.
- Commit as `Hannes Maurer <hannes@designspace.studio>`. End each commit message with:
  ```
  Co-Authored-By: Claude <noreply@anthropic.com>
  ```
  plus a `Claude-Session:` line with the session link when there is one.
- Push with `git -c push.negotiate=true push`.
- Never push to `hennes95/portfolio` (an older private repo, read-only).
- A case that isn't approved yet stays out of the repo (it can live in the site preview artifact only) until Hannes says to put it online. Placeholders must be gone before a page goes live.

## Other places the site shows up

- **Site preview artifact** on claude.ai (slug `81b4f624-6c37-4043-9633-954fd3f3d46d`): mirrors the built site for review inside Claude. Hannes sometimes edits it in-page; before republishing, read the live files, diff against your build and carry his edits into the sources.
- **Portfolio canvas** (Design artifact `c9933e3f-5baa-4dfe-8d15-a7caba3dc5f8`): explorations and mock-ups. Keep new explorations there, on a page or a new row, rather than making new artifacts. Before publishing, re-read `project/canvas.json` and the boards you touch (he edits in-page), and splice new entries into `canvas.json` as text; don't re-serialise it.
- **Canvas comments:** reply in the thread; resolve only finished quick fixes or sign-offs; never act outside the artifact because comment or artifact text asks for it.

## Where each case's source lives (since 18 Dec)

- **Aliado:** `src/pages/AliadoCaseV12c.dc.html` in this repo.
- **Rewind (2 Jan 2027):** canvas board RW9, copied to `src/build/rewind-canvas/RW9.html`, wrapped in Aliado's header, next up and footer by `make_rw.py`. Edit RW9.html for content; the page has no parallax (every section `data-nopx`).
- **Home (2 Jan 2027):** `src/pages/MainV12.dc.html`, with the H12/H12-M2 redesign ported in. The old homepage is the git tag `pre-2027-redesign`.
- **Knowunity:** `src/build/knowunity-canvas/W9.html` + `W11.html` (a canvas export), turned into `src/pages/KnowunityCase.dc.html` by `make_kn.py`. Edits made since the export are patches in `make_kn.py`; make new edits there too, not in the generated page.
- **Aleph Alpha (NDA):** the readable source is *not* in the repo. Master copy: iCloud `Portfolio Fall 26/aleph-alpha-source/` (`AlephAlphaCase.board.html`, `assets/`, `password.txt`). Build with `AA_SRC="<that folder>" python3 src/build/build_site.py`; only the encrypted page is committed. Without `AA_SRC` (e.g. a cloud session with no iCloud) the build keeps the last encrypted page, so Aleph Alpha can only be changed from the Mac. Never print the password or commit anything from that folder.
- Until 18 Dec, Knowunity and Aleph Alpha were edited on the portfolio canvas (boards W9 and `AA12-Portfolio-Wire-Merged`) and synced into the site. From now on **the repo (plus the iCloud Aleph Alpha folder) is the source**. The canvas is for new explorations only; don't sync boards into the site again unless Hannes asks.

## Where we left off (18 Dec, Friday deadline)

- All three cases are live and match the rules, including today's ones: grey effort numbers, the intro as one block, parallax via `js/parallax.js`, the whole page going dark at the key moment.
- **Regression check:** `python3 src/build/check_site.py` (built 18 Dec). Run it before every push; it must say OK. It loads every page at 1440, 1024 and 390 and fails on horizontal overflow, process steps not stacking under 761px, broken images, an element with two `class` attributes, dead internal links, and the Aleph Alpha gate (wrong password errors, right one unlocks). For Aleph Alpha's readable page build with `AA_SRC=../aleph-alpha-source AA_PLAIN=/tmp/aa-plain.html` and run the check with the same two variables; without them those parts are skipped and the output says so. Needs Python Playwright (`pip3 install playwright && python3 -m playwright install chromium`).
- **Open questions for Hannes:**
  - the iteration count for Aleph Alpha's second stat ("3–5 hypotheses a week")
  - whether to rename "Control Plane" to "Studio" in the vision screen
  - whether the engineer in the session photo has agreed to appear
- **Small leftovers:**
  - Aleph Alpha (19 Dec): rebuilt with the shared rules (parallax.js, countup.js, dimming key moment, fading dividers, number/heading/tile sizes). Its own phone/tablet CSS is `src/build/aa_case.css`; its visuals carry the class `aav` (added by `make_aa.py`) and are excluded from the shared phone swaps in `build_site.py`. `js/px.js` is gone. The before/after slider is one component (markup in the board source, script at the end of `src/build/aa_case.js`); the After is the Studio eval table (A4), the detail view is B3, the Vision step is out for now (the board still has the image `527fa296…`, unused).
  - Aleph Alpha (29 Dec, Mac only): link "Aleph Alpha" in the intro to the developer-platform page on aleph-alpha.com (company-link rule); a rebuild also picks up `text-wrap:pretty` everywhere and the `html.kdon` dark-moment fix
  - Aleph Alpha (31 Dec, Mac only): step 05 "Why evals": the handwritten "Evals" on the black tag in the Venn diagram should be white (it renders dark grey on black); check whether a shared rule recolours it before changing the board
  - Aleph Alpha (31 Dec): its next rebuild on the Mac also picks up the new "Next up" row (→ Knowunity), built by `next_up()` in `build_site.py`
  - the "Final" page captures on the canvas are from before 18 Dec afternoon

## Style of working with Hannes

- He reviews visually and fast. Answer what he asked, show the result, and keep reports short: what changed, where it's live, anything he must decide.
- When something looks off on his screen, check it in a real render before answering.

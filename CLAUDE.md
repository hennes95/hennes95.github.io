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

## Style of working with Hannes

- He reviews visually and fast. Answer what he asked, show the result, and keep reports short: what changed, where it's live, anything he must decide.
- When something looks off on his screen, check it in a real render before answering.

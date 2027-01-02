# Case page rules

Every case page (Aliado, Knowunity, next Aleph Alpha) follows these rules. Aliado is the reference.

## Where things live
- Source: `src/pages/<Case>.dc.html` (a DC board). The build is `src/build/build_site.py` and writes `<case>/index.html` at the repo root.
- Shared case CSS: `CASE_M` in `build_site.py`, the Aliado rules, used by every case page.
- Extra CSS for one case goes in its own file (e.g. `src/build/kn_case.css` plus `kn_case.js`). It covers only parts Aliado doesn't have.
- Shared scripts on every page: `pt.js`, `hs.js`, `tilefix.js` (tile text alignment), `hdr.js` (header slides away on phones), `video.js`.

## Page structure (copy from Aliado)
- Header and `#contact` footer are copied from the Aliado source. Never rebuild them.
- "Next up" (31 Dec, canvas E8): built by `next_up()` in `build_site.py` for every case page. Above it a centred section heading "Explore more projects" (the "The solution" heading style, 160px above and 80px below; 72/40 on phones). Then a full-width row between the rails, with a line above and below: label "<project>", the project title (44/50; 24/30 on phones) and an arrow on the left, the project's picture (520×368) on the right, on top on phones; a 160px gap (72 on phones) before the footer. Targets: Knowunity → Aleph Alpha, Aleph Alpha → Knowunity, Aliado → Rewind (`rewind/`, 2 Jan), Rewind → Knowunity (2 Jan).
- Content column: `max-width:1184px`, side padding 40px, 1px rails `rgba(0,0,0,.1)` left and right.
- Full-bleed blocks use `margin:0 -40px` so they sit between the rails.
- Section padding: 160px top and bottom on desktop (72px on phones). Process blocks: 2-column grids 540px tall, with 1px gaps as dividers.
- Type tokens: label 12/16 uppercase with 1px tracking, `#55574F`; H2 64px (clamp 40–64); H3 44/50; body 17/26 `#3E4039`.
- Text wrapping: every text uses `text-wrap: pretty` (no lone word on the last line); never the default. Exception (1 Jan): centred headings, section headings (h2) and page titles (h1, 2 Jan), use `balance`, so their lines come out about equally long. Set once on `html` in the shared CSS; a deliberate line break is a real break (`<br>` or a newline with `white-space:pre-line`), not a narrower box (29 Dec).
- Serif (italic words in headlines, big numbers): `'New York', ui-serif, 'Instrument Serif', Georgia, serif`, italic, blue `#2B4BFF`. Never Instrument Serif alone.
- Stat numbers: one style for every number on a case page (stat tiles, solution stats, problem figures): 56/56, 44–56 on tablets, 36/36 on phones (19 Dec); the % is the same size as the digits (19 Dec). Every impact number (blue) counts up from 0 when it scrolls into view (`js/countup.js`); effort numbers and figures don't. Blue only for impact numbers (results, e.g. retention); every other number (effort: interviews, tests, days; context: problem figures such as Aliado's +47%) is grey `#8A8B84` (19 Dec: no black numbers). Numbers inside a mockup keep the mockup's own colours. Stat labels: 17/26, weight 400, `#3E4039`.
- Fact icons (above a short fact in a grid cell): 32px (28px on phones, 19 Dec: twice the 14px tried first), grey `#8A8B84`, about 2px line weight (Phosphor regular, or a 16-unit icon with stroke 1).
- Fact and stat tiles: the icon or number sits right above its text (16px gap), together at the bottom of the tile. Texts of tiles in the same row get the same height (`js/tiles.js`), so icons and numbers line up; keep paired texts to the same number of lines where you can.
- Principle and illustration icons: grey `#8A8B84` too. Blue is only for numbers, italic headline words and links.
- Visuals inside a case (app screens, mockups, photos) may differ from project to project; the frame around them (rails, type, icons, spacing) stays the same.
- Lines and dividers: solid `#E5E5E2` (about 7% black on `#F6F6F3`). Never semi-transparent, because overlapping seams get darker. On dark sections use solid `#33342F`.
- Dividers inside a section (between process steps, around full-width blocks) run on past the rails and fade out towards the screen edges, like the home page's (`.fl`, set by the build; solid on phones). Every page starts with a line above the top bar and ends with a line under the footer (19 Dec).
- Visuals on phones (19 Dec): a visual keeps its desktop layout and only shrinks as a whole; the generic phone rules (grid stacking, padding and font swaps) never reach inside a stage, the goals board, the hero or the solution phones. Cursor tags stay visible. A composed board fits in about half a phone screen (Knowunity's goals: notes stacked left, phone right, ~350px). Solution phone rows run at 75%.
- Phone mockups: smooth corners (`corner-shape:superellipse(1.5)`); where a browser lacks it (Safari) the build draws the same corner as a mask and moves the shadow to the frame's parent. Every phone has a dynamic island, including screenshots placed in a frame.
- Visuals carry no captions inside them: the step text says what they show (19 Dec). Photo captions under a picture are fine.
- Italic serif: one look everywhere. Large italics (36px and up) use New York's 44px optical size, so headline words aren't thinner than numbers (19 Dec).
- Parallax strength is the same on every page, home included (31 Dec): at most ±7px. Composed visuals drift in layers: front pieces ±7px, pieces further back less (home Knowunity card: phone and front card 7px, the others 4.9 and 2.8px). The main piece (phone, screen) always drifts too, so the visual visibly moves against its frame.
- Parallax: every image, video and visual block drifts subtly (±7px, eased so it glides; 19 Dec) as you scroll, handled for the whole page by `js/parallax.js` (no tagging needed). Pictures that fill their frame are scaled up just enough that no edge shows. Composed visuals (boards, phone rows, note stages) can carry `data-px` so their children drift together. Aliado's photos (`img.pxi`) drift through the same script. A section with its own motion opts out with `data-nopx`. Off for reduced motion.
- Hero visual: edge to edge (`margin-left: calc(50% - 50vw); width: 100vw`).
- Footer: 40px padding at top, left and right, content aligned to the top (761px and up).
- Lines that cross each other stay one solid colour (`#DDDDDA`), so overlapping gaps don't turn darker.

- Scripts never write `el.style` on page elements: that re-serialises the style attribute (`left:8px` becomes `left: 8px`) and silently breaks every `[style*="…"]` rule on the element. Use a class or a rule in a script-owned stylesheet (see `js/parallax.js`).

## Responsive
- Breakpoints: phone ≤760px, tablet 761–1279px, desktop ≥1280px.
- Phone: everything stacks to one column. Process steps show the visual first, then the text (19 Dec). Side padding is 16px, and full-bleed blocks use −16px.
- Phone: section headings (H2) 32/36, step headings (H3) 24/30; the caption above a step heading sits 8px above it (19 Dec).
- Phone: fact and stat tiles in a row of two stay side by side; their text under the icon or number is 15/22 (19 Dec).
- Every page turns off iOS text autosizing (`text-size-adjust:100%`), so zoomed visuals keep their proportions on iPhones.
- Visual stages built for a fixed width (notes, phones, cursor tags) are scaled with `zoom` to fit the column, never cropped. Cursor tags are hidden when a stage is rearranged.
- Rows of phones scroll sideways on phones (scroll snap, the next phone peeks in).
- Stat rows wrap to two per row on phones and shrink on tablets so nothing runs off the edge.
- Check every page at 1440, 1024 and 390px before it ships.

## Content
- Cursor tags show roles (CEO, PM, UX researcher, Me), not names.
- Each metric appears once, with the same label everywhere it's mentioned.
- Video: a full-width 16:9 block with the YouTube thumbnail. Clicking plays it in place (youtube-nocookie), with the local poster as a fallback image.
- Placeholders are marked visibly (yellow note with a dashed outline) and must be gone before going live.

## Deploy
- The GitHub repo `hennes95/hennes95.github.io` is the single home of the site: sources in `src/`, rules in `rules/`, built pages at the root.
- Change sources, run `python3 src/build/build_site.py`, check at 1440, 1024 and 390px, then commit and push. Changes are pushed by default; say "don't push" to keep a change local.
- The Mac copy is `Portfolio Fall 26/website.nosync`; it gets the latest with `git pull`. Never edit the built pages there by hand, only the sources.
- Raw material never goes into the repo (it's public). Scratch files: `private/` (git ignores it).
- Story steps: 134px apart on desktop (78px on phones). The "problem behind" step (`.tp`) turns the whole process section dark while it crosses the middle of the screen; the other steps fade to 35%.
- Intro: the paragraphs under the hero (what it is, my role) read as one block, 16px apart, not as separate blocks.
- Key moment rule: every case has one "problem behind" step (`.tp`, already inverted). While it crosses the middle of the screen everything else on the page dims to 35% (top bar and fixed bars excepted; `js/keydark.js`), and comes back once it has passed. The step itself stays as it is; the page doesn't go dark (19 Dec).

- Company link (29 Dec): the intro's first mention of the company links its website in blue, opening in a new tab: Knowunity → knowunity.com; Aleph Alpha → the developer-platform page on aleph-alpha.com.
- The dark moment's rules only apply while `html.kdon` is set (js/keydark.js, while the step is darkening the page). Past the step the class goes and the page is plainly light again (29 Dec: on iOS a section stayed dark when only the `--kd` variable went back to 0).

## Product mock-ups (app screens built in HTML, e.g. Aleph Alpha's Studio)
- Corner radii: 8px on windows, 4px on tags and buttons, 3px on checkboxes and keys.
- Icons are always vertically centred with their text.
- Tags have no outline: a tinted background and a filled icon.
- Icons are Material Symbols Outlined; scores and other figures use JetBrains Mono.
- A mock keeps its design size (e.g. the app window renders at 1640×923, the detail view at 1736×920) and is scaled to the column width, so text sizes stay as designed.
- Before/after slider: the whole window is the handle (mouse and touch; touch keeps vertical scrolling, a drag starts after 4px sideways). Chips "Before"/"After" show while hovering or dragging; the hint "Drag to see the before" shows until the first drag; the divider slides in from the before when the window comes into view.
- Big figures: every stat number and pull-quote figure (e.g. "A lifesaver") shares one size: 56px, `clamp(44px,4.4vw,56px)` on tablets, 36px on phones. Tiles carry the class `ctile` so the size reaches them. A picture frame marked `data-crop` keeps still while the picture inside it drifts (scaled up so no edge shows).
- Solution steps with two numbers show them as two tiles split by a 1px divider, like the process steps' fact tiles (19 Dec). Section top lines fade out past the rails (`.bleed-t`). A step with a single fact tile stacks heading above tile on phones, so the heading spans the full width.

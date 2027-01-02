"""Regression check for the built site. Run it before every push:

    python3 src/build/check_site.py

Loads home, Aliado, Knowunity and (if a readable build is given) Aleph Alpha at
1440, 1024 and 390px and fails on:
  - horizontal overflow (the page scrolls sideways)
  - process steps that don't stack to one column under 761px
  - broken images (failed requests, <img> that didn't decode)
  - an element with two class attributes (in the built HTML)
  - dead internal links (missing page or missing #anchor)
  - the Aleph Alpha password gate: a wrong password must show the error,
    the right one must unlock the case

Aleph Alpha: the readable page never enters the repo. To check it, build with
    AA_SRC=../aleph-alpha-source AA_PLAIN=/tmp/aa-plain.html python3 src/build/build_site.py
and run this script with the same AA_PLAIN (and AA_SRC, or AA_PASS, for the password).
Without them those checks are skipped and say so. The password is never printed.

Needs Python Playwright (pip3 install playwright && python3 -m playwright install chromium).
Exit code 0 = all clear, 1 = something failed.
"""
import os, re, sys, threading, functools, http.server, socketserver, urllib.parse

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
WIDTHS = (1440, 1024, 390)
PAGES = [('home', '/'), ('aliado', '/aliado/'), ('knowunity', '/knowunity/'), ('rewind', '/rewind/')]
AA_PLAIN = os.environ.get('AA_PLAIN')
AA_PLAIN_URL = '/aleph-alpha/__plain__.html'  # served from AA_PLAIN, so '../' paths resolve like the real page
fails, notes = [], []


def fail(where, msg): fails.append(f'{where}: {msg}')


# ---------- static: two class attributes on one element
def static_checks():
    files = ['index.html', 'aliado/index.html', 'knowunity/index.html', 'rewind/index.html']
    srcs = [(f, open(os.path.join(ROOT, f)).read()) for f in files]
    if AA_PLAIN and os.path.exists(AA_PLAIN): srcs.append(('aleph-alpha (readable)', open(AA_PLAIN).read()))
    for name, s in srcs:
        s = re.sub(r'<script\b.*?</script>', '', s, flags=re.S)
        for m in re.finditer(r'<[a-zA-Z][\w-]*\s[^>]*>', s):
            if len(re.findall(r'\sclass\s*=', m.group(0))) > 1:
                fail(name, 'element with two class attributes: ' + m.group(0)[:120])


# ---------- local server (serves the repo; AA_PLAIN under a fake path)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def translate_path(self, path):
        if AA_PLAIN and urllib.parse.urlparse(path).path == AA_PLAIN_URL: return AA_PLAIN
        return super().translate_path(path)


def serve():
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), functools.partial(H, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}'


def launch(p):
    try: return p.chromium.launch()
    except Exception:
        exe = os.environ.get('CHROME_PATH') or '/opt/pw-browsers/chromium'
        return p.chromium.launch(executable_path=exe, args=['--headless', '--no-sandbox'])


SCROLL = '''async () => { const h = () => document.documentElement.scrollHeight;
  for (let y = 0; y < h(); y += innerHeight * .8) { scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); }
  scrollTo(0, 0); await new Promise(r => setTimeout(r, 300)); }'''

PROBE = '''() => {
  const vw = document.documentElement.clientWidth, out = {};
  out.scrollW = document.documentElement.scrollWidth; out.vw = vw;
  // elements sticking out on the right that nothing clips
  const clipped = el => { for (let a = el.parentElement; a && a !== document.body; a = a.parentElement) {
      const o = getComputedStyle(a); if (o.overflowX !== 'visible' || o.contain.includes('paint')) return true; } return false; };
  out.over = [];
  for (const el of document.querySelectorAll('body *')) {
    const r = el.getBoundingClientRect(); if (!r.width || r.right <= vw + 1) continue;
    const cs = getComputedStyle(el); if (cs.position === 'fixed' || cs.visibility === 'hidden') continue;
    if (clipped(el)) continue;
    out.over.push((el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\\s+/).join('.') : '')
      + ' right=' + Math.round(r.right) + ' "' + (el.textContent || '').trim().slice(0, 40) + '"'));
    if (out.over.length > 6) break;
  }
  // images that didn't decode
  out.badImg = [...document.images].filter(i => i.complete && i.naturalWidth === 0 && (i.currentSrc || i.src)).map(i => (i.currentSrc || i.src).slice(0, 100));
  // process steps: every step grid in #proc must be one column under 761px
  out.steps = [];
  const proc = document.getElementById('proc');
  if (proc) for (const g of proc.querySelectorAll('.pstep, [style*="height:540px"]')) {
    const cs = getComputedStyle(g); if (cs.display !== 'grid') continue;
    const cols = cs.gridTemplateColumns.trim().split(/\\s+/).length;
    out.steps.push({cols, txt: g.textContent.trim().slice(0, 40)});
  }
  // links and ids
  out.links = [...document.querySelectorAll('a[href]')].map(a => a.href);
  out.ids = [...document.querySelectorAll('[id]')].map(e => e.id);
  return out; }'''


def check_page(ctx, base, name, path, width, link_bag):
    pg = ctx.new_page(viewport={'width': width, 'height': 900})
    bad = []
    pg.on('response', lambda r: r.url.startswith(base) and r.status >= 400 and bad.append(f'{r.status} {r.url[len(base):]}'))
    pg.on('requestfailed', lambda r: r.url.startswith(base) and bad.append(f'failed {r.url[len(base):]}'))
    pg.goto(base + path, wait_until='networkidle')
    pg.evaluate(SCROLL); pg.wait_for_timeout(400)
    o = pg.evaluate(PROBE)
    w = f'{name} @{width}'
    if o['scrollW'] > o['vw'] + 1:
        fail(w, f"scrolls sideways ({o['scrollW']}px wide in {o['vw']}px): " + '; '.join(o['over'][:4]))
    for b in sorted(set(bad)): fail(w, 'broken request ' + b)
    for b in o['badImg']: fail(w, 'image did not load ' + b)
    if width < 761:
        for s in o['steps']:
            if s['cols'] > 1: fail(w, f"process step not stacked ({s['cols']} columns): \"{s['txt']}\"")
    link_bag.setdefault(path, {'ids': set(o['ids']), 'links': set()})
    link_bag[path]['ids'] |= set(o['ids']); link_bag[path]['links'] |= set(o['links'])
    pg.close()


def check_links(ctx, base, link_bag):
    ids_of = {p: v['ids'] for p, v in link_bag.items()}
    for src, v in link_bag.items():
        for href in sorted(v['links']):
            if not href.startswith(base): continue
            u = urllib.parse.urlparse(href[len(base):]); path = u.path or '/'
            if path not in ids_of:
                fs = os.path.join(ROOT, path.lstrip('/'))
                if os.path.isdir(fs): fs = os.path.join(fs, 'index.html')
                if path == AA_PLAIN_URL: pass
                elif not os.path.exists(fs): fail(src, f'dead link {path}'); continue
                if u.fragment:  # target page not loaded yet: load it once to collect ids
                    pg = ctx.new_page(viewport={'width': 1440, 'height': 900}); pg.goto(base + path, wait_until='networkidle')
                    ids_of[path] = set(pg.evaluate('() => [...document.querySelectorAll("[id]")].map(e => e.id)')); pg.close()
            if u.fragment and path in ids_of and urllib.parse.unquote(u.fragment) not in ids_of[path]:
                fail(src, f'dead anchor {path}#{u.fragment}')


def aa_password():
    if os.environ.get('AA_PASS'): return os.environ['AA_PASS']
    for d in (os.environ.get('AA_SRC'), os.path.join(ROOT, 'private', 'aleph-alpha')):
        if d and os.path.exists(os.path.join(d, 'password.txt')): return open(os.path.join(d, 'password.txt')).read().strip()
    return None


def check_gate(ctx, base):
    w = 'aleph-alpha gate'
    pg = ctx.new_page(viewport={'width': 1024, 'height': 900})
    pg.goto(base + '/aleph-alpha/', wait_until='networkidle')
    pg.fill('#pw', 'definitely-wrong'); pg.click('button[type=submit]')
    try: pg.wait_for_function('() => document.getElementById("err") && document.getElementById("err").textContent.length > 0', timeout=15000)
    except Exception: fail(w, 'a wrong password shows no error')
    pg.close()
    pw = aa_password()
    if not pw:
        notes.append('aleph-alpha gate: right password not tested (set AA_SRC or AA_PASS)'); return
    pg = ctx.new_page(viewport={'width': 1024, 'height': 900})
    pg.goto(base + '/aleph-alpha/', wait_until='networkidle')
    pg.fill('#pw', pw); pg.click('button[type=submit]')
    try: pg.wait_for_function('() => !document.getElementById("pw") && document.querySelector("header") && /Next up|Explore more projects/.test(document.body.textContent)', timeout=20000)
    except Exception: fail(w, 'the right password does not unlock the case')
    pg.close()


def main():
    from playwright.sync_api import sync_playwright
    static_checks()
    srv, base = serve()
    pages = list(PAGES)
    if AA_PLAIN and os.path.exists(AA_PLAIN): pages.append(('aleph-alpha', AA_PLAIN_URL))
    else: notes.append('aleph-alpha readable page not checked (build with AA_SRC and AA_PLAIN, then pass AA_PLAIN here)')
    link_bag = {}
    with sync_playwright() as p:
        br = launch(p); ctx = br
        for name, path in pages:
            for wd in WIDTHS:
                check_page(ctx, base, name, path, wd, link_bag)
        check_links(ctx, base, link_bag)
        check_gate(ctx, base)
        br.close()
    srv.shutdown()
    for n in notes: print('skip  ' + n)
    for f in dict.fromkeys(fails): print('FAIL  ' + f)
    checked = ', '.join(n for n, _ in pages)
    print(f'{"FAILED" if fails else "OK"}: {checked} at {", ".join(map(str, WIDTHS))}px, {len(set(fails))} problem(s)')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()

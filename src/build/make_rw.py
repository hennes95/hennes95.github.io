"""Rewind case page (2 Jan 2027): canvas board RW9 (src/build/rewind-canvas/RW9.html, with Hannes' in-page edits)
inside Aliado's header, "Next up" and footer, like make_aa.py does for Aleph Alpha.

Kept from the board: the intro with facts, the five story sections and the device hero (.ovl: Mac, iPhone and
Watch as SVG frames). Not kept: the board's own "Back to all work" row (Aliado's "Next up" replaces it) and its
drift script for the hero devices: this page has no parallax (every section carries data-nopx, 2 Jan).
Images: /_blob/<id> -> assets/<id>.webp (fix_blobs in build_site.py).
"""
import os, re


def assemble(root):
    """Return (title, helmet, body) of the case page; the caller adds Aliado's script."""
    def helm(s): return s[s.index('<helmet>') + 8:s.index('</helmet>')]
    def body(s): return s[s.index('</helmet>') + 9:s.index('</x-dc>')]
    board = open(os.path.join(root, 'src', 'build', 'rewind-canvas', 'RW9.html')).read()
    AL = open(os.path.join(root, 'src', 'pages', 'AliadoCaseV12c.dc.html')).read()
    ab = body(AL)
    sec = re.split(r'(?=<section)', body(board))
    back = [i for i, x in enumerate(sec) if '>Back to all work<' in x]
    assert len(back) == 1, 'RW9: expected one "Back to all work" row'
    content = ''.join(sec[1:back[0]])
    assert content.count('data-nopx') == content.count('<section'), 'RW9: every section needs data-nopx'
    # Aliado's header, "Next up" (pointing to Knowunity: next_up() in build_site.py turns it into the row) and footer
    header = ab[ab.index('<header'):ab.index('</header>') + 9]
    an = ab.index('class="nxt"'); s0 = ab.rfind('<section', 0, an); s1 = ab.index('</section>', an) + 10
    nxt = ab[s0:s1].replace('href="MainV12.dc.html"', 'href="../knowunity/"', 1)
    footer = ab[ab.index('<section id="contact"'):]
    b = ab[:ab.index('<header')] + header + content + nxt + footer
    b = b.replace('href="MainV12.dc.html"', 'href="../"').replace('href="AliadoCaseV12.dc.html"', 'href="../aliado/"')
    assert '.dc.html' not in b
    left = re.findall(r'\{\{[^}]*\}\}', b)
    assert not left, left[:5]
    # the board's own CSS: only the hero (.ovl); the rest of its helmet is Aliado's, which comes from Aliado
    hb = helm(board)
    i = hb.index('/* RW5: the three screens overlap')
    ovl_css = hb[i:hb.index('</style>', i)]
    helmet = helm(AL) + '<style>\n' + ovl_css + '\n</style>'
    return 'Rewind · Hannes Maurer', helmet, b

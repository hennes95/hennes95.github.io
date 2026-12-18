"""Aleph Alpha case: built from a private source and published only encrypted.

The readable case (board HTML + images) lives outside the public repo:
  1. $AA_SRC if set, else
  2. private/aleph-alpha/ in the repo (gitignored).
Master copy on the Mac: iCloud "Portfolio Fall 26/aleph-alpha-source/".
That folder holds AlephAlphaCase.board.html (the merged wireframe board from the
portfolio canvas), assets/<blob id>.<ext> and password.txt.

The page is assembled like the Knowunity case (Aliado header, "Next up", footer),
images are inlined, and the whole HTML is encrypted with AES-GCM (key from the
password via PBKDF2-SHA256). aleph-alpha/index.html only holds a password screen
and the ciphertext, so the repo never contains the case in clear text.
Without the private source, build() does nothing and the last encrypted page stays.
"""
import os, re, io, json, base64, secrets

ITER = 250000


def src_dir(root):
    for d in (os.environ.get('AA_SRC'), os.path.join(root, 'private', 'aleph-alpha')):
        if d and os.path.exists(os.path.join(d, 'AlephAlphaCase.board.html')):
            return d
    return None


def _img_data(path):
    from PIL import Image
    im = Image.open(path)
    im = im.convert('RGB')
    if im.width > 2000:
        im = im.resize((2000, round(im.height * 2000 / im.width)), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, 'WEBP', quality=82, method=5)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()


def assemble(root, sd):
    """Return (title, helmet, body) of the readable case page."""
    def helm(s): return s[s.index('<helmet>') + 8:s.index('</helmet>')]
    def body(s): return s[s.index('</helmet>') + 9:s.index('</x-dc>')]
    board = open(os.path.join(sd, 'AlephAlphaCase.board.html')).read()
    AL = open(os.path.join(root, 'src', 'pages', 'AliadoCaseV12c.dc.html')).read()
    ab = body(AL)
    sec = re.split(r'(?=<section)', body(board))
    nx = [i for i, x in enumerate(sec) if 'Next up' in x]
    assert nx, 'no Next up section on the board'
    content = ''.join(sec[1:nx[0]])
    # Aliado's header, "Next up" and footer
    header = ab[ab.index('<header'):ab.index('</header>') + 9]
    an = ab.index('class="nxt"'); s0 = ab.rfind('<section', 0, an); s1 = ab.index('</section>', an) + 10
    nxt = ab[s0:s1].replace('href="MainV12.dc.html"', 'href="../knowunity/"').replace('>Back to all work<', '>Knowunity myAI<')
    footer = ab[ab.index('<section id="contact"'):]
    root_div = ab[:ab.index('<header')]
    b = root_div + header + content + nxt + footer
    # canvas bindings -> static values (the slider is driven by aa_case.js)
    b = b.replace('ref="{{ setCmp }}"', 'id="aaCmp"')
    b = b.replace('width:{{ beforeW }}', 'width:50%').replace('left:{{ beforeW }}', 'left:50%')
    b = b.replace('opacity:{{ tagOp }}', 'opacity:0')
    b = re.sub(r'\s(?:value|onChange|onPointerDown|onPointerUp|onBlur)="\{\{ \w+ \}\}"', '', b)
    b = b.replace('<input class="cmp-in" type="range"', '<input class="cmp-in" type="range" value="50"')
    b = b.replace('href="MainV12.dc.html"', 'href="../"').replace('href="AliadoCaseV12.dc.html"', 'href="../aliado/"')
    assert '.dc.html' not in b
    left = re.findall(r'\{\{[^}]*\}\}', b)
    assert not left, left[:5]
    # scaled product mocks: mark them so aa_case.js can fit them to any width
    b = b.replace('<div style="position:relative;width:1736px;height:920px;transform:scale(', '<div data-sc="1736x920" style="position:relative;width:1736px;height:920px;transform:scale(')
    b = b.replace('<div style="position:absolute;left:0;top:0;width:2048px;height:994px;transform:scale(', '<div data-sc="2048x994" style="position:absolute;left:0;top:0;width:2048px;height:994px;transform:scale(')
    b = b.replace('<div style="position:relative;width:1264px;height:711px;', '<div data-sc="1264x711" style="transform-origin:0 0;position:relative;width:1264px;height:711px;')
    # images inline
    ad = os.path.join(sd, 'assets')
    cache = {}
    def blob(m):
        k = m.group(1)
        if k not in cache:
            f = [x for x in os.listdir(ad) if x.startswith(k)]
            assert f, 'missing asset ' + k
            cache[k] = _img_data(os.path.join(ad, f[0]))
        return cache[k]
    b = re.sub(r'/_blob/([0-9a-f]{32})', blob, b)
    helmet = helm(AL) + helm(board).replace('<title>', '<!--t-->').replace('</title>', '<!--/t-->')
    helmet = re.sub(r'/_blob/([0-9a-f]{32})', blob, helmet)
    return 'Aleph Alpha · Hannes Maurer', helmet, b


def encrypt(html, password):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    from cryptography.hazmat.primitives import hashes
    salt = secrets.token_bytes(16); iv = secrets.token_bytes(12)
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(password.encode())
    ct = AESGCM(key).encrypt(iv, html.encode(), None)
    e = lambda x: base64.b64encode(x).decode()
    return {'s': e(salt), 'i': e(iv), 'n': ITER, 'c': e(ct)}


GATE = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Aleph Alpha · Hannes Maurer</title><meta name="robots" content="noindex">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet">
<style>
html,body{margin:0;background:#F6F6F3;color:#121212;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text",Inter,system-ui,sans-serif}
.g-top{height:64px;border-bottom:1px solid #E5E5E2}.g-top div{max-width:1184px;height:100%;margin:0 auto;padding:0 40px;box-sizing:border-box;border-left:1px solid #E5E5E2;border-right:1px solid #E5E5E2;display:flex;align-items:center}
.g-top a{display:inline-flex;align-items:center;gap:10px;color:#121212;text-decoration:none;font-size:15px;font-weight:600}
main{max-width:1184px;margin:0 auto;padding:160px 40px;box-sizing:border-box;border-left:1px solid #E5E5E2;border-right:1px solid #E5E5E2;min-height:calc(100vh - 65px);text-align:center}
.eb{display:block;font-size:12px;line-height:16px;font-weight:500;letter-spacing:1px;text-transform:uppercase;color:#55574F}
h1{margin:16px auto 0;max-width:760px;font-weight:500;font-size:clamp(36px,5vw,64px);line-height:1.06;letter-spacing:-1.8px;text-wrap:balance}
h1 em{font-family:'New York',ui-serif,'Instrument Serif',Georgia,serif;font-style:italic;font-weight:400;color:#2B4BFF}
p{margin:16px auto 0;max-width:460px;font-size:17px;line-height:26px;color:#3E4039}
form{margin:48px auto 0;max-width:420px;display:flex;border:1px solid #121212;border-radius:0;overflow:hidden;background:#fff}
input{flex:1;min-width:0;border:0;padding:0 22px;height:56px;font:inherit;font-size:16px;background:transparent;outline:none}
button{border:0;background:#121212;color:#F6F6F3;font:inherit;font-size:15px;font-weight:600;padding:0 24px;cursor:pointer}
form:focus-within{outline:2px solid #2B4BFF;outline-offset:2px}
.err{min-height:22px;margin-top:14px;font-size:14px;color:#C2362B}
.chk main{visibility:hidden}.shake{animation:sh .35s}@keyframes sh{25%{transform:translateX(-6px)}75%{transform:translateX(6px)}}
@media (max-width:760px){.g-top div{padding:0 16px;margin:0 16px}main{padding:72px 16px;margin:0 16px}form{flex-direction:column}input{flex:none;height:52px}button{height:52px}}
</style></head><body>
<div class="g-top"><div><a href="../"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><path d="M22 12H4M11 4.8L3.8 12 11 19.2"/></svg>Back</a></div></div>
<main>
<span class="eb">2024–2025 · Aleph Alpha · Studio</span>
<h1>This case is <em>under NDA</em></h1>
<p>Enter the password I shared with you to open it.</p>
<form id="f" autocomplete="off"><input id="pw" type="password" placeholder="Password" aria-label="Password" autofocus><button type="submit">Open case</button></form>
<div class="err" id="err" role="alert"></div>
</main>
<script>
var P=__PAYLOAD__;
function b(s){return Uint8Array.from(atob(s),function(c){return c.charCodeAt(0)})}
function show(html){document.open();document.write(html);document.close();}
async function key(pw){var k=await crypto.subtle.importKey('raw',new TextEncoder().encode(pw),'PBKDF2',false,['deriveKey']);
return crypto.subtle.deriveKey({name:'PBKDF2',salt:b(P.s),iterations:P.n,hash:'SHA-256'},k,{name:'AES-GCM',length:256},true,['decrypt']);}
async function open_(k){var pt=await crypto.subtle.decrypt({name:'AES-GCM',iv:b(P.i)},k,b(P.c));return new TextDecoder().decode(pt);}
(async function(){var r=null;try{localStorage.removeItem('aa-k');r=sessionStorage.getItem('aa-k')}catch(_){}if(!r)return;document.documentElement.classList.add('chk');try{if(document.readyState!=='complete')await new Promise(function(z){addEventListener('load',z)});var k=await crypto.subtle.importKey('raw',b(r),'AES-GCM',true,['decrypt']);show(await open_(k));}catch(e){try{sessionStorage.removeItem('aa-k')}catch(_){}document.documentElement.classList.remove('chk');}})();
document.getElementById('f').addEventListener('submit',async function(e){e.preventDefault();var pw=document.getElementById('pw').value,er=document.getElementById('err');er.textContent='';
try{var k=await key(pw);var html=await open_(k);try{var raw=new Uint8Array(await crypto.subtle.exportKey('raw',k));sessionStorage.setItem('aa-k',btoa(String.fromCharCode.apply(null,raw)));}catch(_){}show(html);}
catch(x){er.textContent='That password doesn’t match. Try again, or write me for access.';var f=document.getElementById('f');f.classList.remove('shake');void f.offsetWidth;f.classList.add('shake');}});
</script>
</body></html>'''


def gate(payload):
    return GATE.replace('__PAYLOAD__', json.dumps(payload))

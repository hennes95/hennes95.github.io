"""Build KnowunityCase.dc.html (site source) from the canvas board W9 (Variant H)
plus the Aliado page's header/footer/helmet, with the story edits agreed on 17 Dec."""
import re, shutil, os
HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = os.path.join(HERE, "..", "pages")

W9 = open(os.path.join(HERE, 'knowunity-canvas', 'W9.html')).read()
W11 = open(os.path.join(HERE, 'knowunity-canvas', 'W11.html')).read()
E8 = open(os.path.join(HERE, 'knowunity-canvas', 'KnHomeItE8.html')).read()   # canvas board KnHomeItE8 (19 Dec handoff)
W5 = open(os.path.join(HERE, 'knowunity-canvas', 'KnS2W5.html')).read()       # canvas board KnS2W5 (19 Dec handoff)
AL = open(os.path.join(PAGES, 'AliadoCaseV12c.dc.html')).read()

def helm(s): return s[s.index('<helmet>') + 8:s.index('</helmet>')]
def body(s): return s[s.index('</helmet>') + 9:s.index('</x-dc>')]

def balanced(x):
    return x.count('<div') == x.count('</div>')

def one(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:80])
    return s.replace(old, new)

wb = body(W9)
ab = body(AL)

# ---- pieces of the W9 board
sec = re.split(r'(?=<section)', wb)
hero, status, process, solution, impact, nextup = sec[1:7]
assert 'Turning a ChatGPT' in hero and 'Status quo' in status and 'The process' in process
assert 'The solution' in solution and 'Impact' in impact and 'Next up' in nextup

# ---- 1 hero / intro
# role sentence under the brief, placed and styled like Aliado's ("I owned the surgeons' side, ...")
hero = one(hero, '<p style="margin:0;max-width:800px;font-size:24px;line-height:34px;letter-spacing:-.3px;font-weight:600;color:#121212;text-wrap:pretty">I led design, working with our PM, our UX researcher, three AI engineers and the CEO.</p>',
           '<p style="margin:0;max-width:800px;font-size:24px;line-height:34px;letter-spacing:-.3px;font-weight:600;color:#121212;text-wrap:pretty">I led design, working with our PM, our UX researcher, three AI engineers and the CEO.</p>')
# intro: the two paragraphs read as one block, 16px apart (rule, 18 Dec)
hero, _n = re.subn(r'gap:56px(">\s*<p style="margin:0;max-width:800px;font-size:24px)', r'gap:16px\1', hero, count=1)
assert _n == 1
LBL = '<span style="display:block;font-size:12px;line-height:16px;font-weight:500;letter-spacing:1px;text-transform:uppercase;color:#55574F">'
VAL = '<p style="margin:6px 0 0;font-size:17px;line-height:26px;font-weight:500;color:#121212">'
hero = one(hero, VAL + '2023–2024</p></div>',
           VAL + '2023–2024</p></div><div>' + LBL + 'Outcome</span>' + VAL +
           'PMF survey 39% → 65%<br>2x app retention in the US</p></div>')

# ---- 2 status quo headline
status = one(status, 'MyAI was our bet on AI, but it was just a&nbsp;<em style="font-family:\'Instrument Serif\',serif;font-style:italic;font-weight:400;color:#2B4BFF;">ChatGPT wrapper</em>',
             'myAI was our bet on AI, but it was <em style="font-family:\'Instrument Serif\',serif;font-style:italic;font-weight:400;color:#2B4BFF;">just a&nbsp;chat</em>')

# ---- 3 process: research step 04 + dark 05
d = process.index('<div style="margin:0 -40px;display:grid;grid-template-columns:1fr 1fr;gap:1px;background:#33342F')
dark = process[d:]
assert dark.endswith('</div></div></section>')
dark = dark[:-len('</div></div></section>')]
assert balanced(dark)
q0 = dark.index('<div style="position:relative;width:420px')
q1 = dark.index('user call (translated)</span></div>') + len('user call (translated)</span></div>')
quote = dark[q0:q1]
assert balanced(quote)
quote = quote.replace('width:420px', 'width:380px').replace('font-size:38px;line-height:42px', 'font-size:32px;line-height:36px')

CUR = ('<div aria-hidden="true" style="position:absolute;{pos};display:flex;{dir}align-items:flex-start;gap:2px;z-index:2">'
       '<svg width="16" height="18" viewBox="0 0 16 18"{flip}><path d="M1 1L14 9L8 10.5L5 17Z" fill="{c}" stroke="#fff" stroke-width="1.2" stroke-linejoin="round"></path></svg>'
       '<span style="margin-top:12px;background:{c};color:#fff;border-radius:10px;padding:2px 8px;font-size:12px;font-weight:600;white-space:nowrap">{n}</span></div>')
def cursor(n, pos, c='#121212', left=False):
    return CUR.format(n=n, pos=pos, c=c, dir='flex-direction:row-reverse;' if left else '',
                      flip=' style="transform:scaleX(-1)"' if left else '')

ICON_CHAT = ('<svg viewBox="0 0 16 16" width="48" height="48" aria-hidden="true" fill="none" stroke="#8A8B84" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" style="display:block">'
             '<path d="M2 3.5C2 2.67 2.67 2 3.5 2H12.5C13.33 2 14 2.67 14 3.5V9.5C14 10.33 13.33 11 12.5 11H6.5L3.5 13.8V11H3.5C2.67 11 2 10.33 2 9.5V3.5Z"></path><path d="M5 5.5H11"></path><path d="M5 8H9"></path></svg>')
ICON_PPL = ('<svg viewBox="0 0 16 16" width="48" height="48" aria-hidden="true" fill="none" stroke="#8A8B84" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" style="display:block">'
            '<circle cx="6" cy="5.5" r="2.5"></circle><path d="M1.5 13.5C1.5 11.29 3.51 9.5 6 9.5C8.49 9.5 10.5 11.29 10.5 13.5"></path><circle cx="11.5" cy="6" r="2"></circle><path d="M11.5 9.5C13.16 9.5 14.5 10.84 14.5 12.5"></path></svg>')
FACT = ('<div style="background:#F6F6F3;padding:28px 40px 32px;display:flex;flex-direction:column;justify-content:flex-end">{i}'
        '<span style="display:block;margin-top:6px;font-size:17px;line-height:26px;font-weight:400;color:#55574F">{t}</span></div>')
PLACE = ('<div style="position:absolute;right:28px;bottom:18px;width:240px;box-sizing:border-box;background:#FFF8C4;border-radius:4px;'
         'box-shadow:0 1px 2px rgba(18,18,18,.10),0 6px 14px -6px rgba(18,18,18,.22);transform:rotate(3deg);padding:16px 18px;z-index:3;outline:2px dashed #E0A800;outline-offset:3px">'
         '<p style="margin:0;font-family:Caveat,cursive;font-weight:500;font-size:24px;line-height:27px;color:#121212">“[Placeholder: a student quote on feeling judged or graded]”</p>'
         '<span style="display:block;margin-top:8px;font-size:12px;line-height:16px;font-weight:500;color:#55574F">UX research study · add the real quote</span></div>')
block04 = (
    '<div style="margin:0 -40px;display:grid;grid-template-columns:1fr 1fr;gap:1px;background:rgba(0,0,0,.12);height:540px;border-top:1px solid rgba(0,0,0,.12);border-bottom:1px solid rgba(0,0,0,.12)">'
    '<div style="position:relative;background-color:#EFEEE9;background-image:radial-gradient(rgba(18,18,18,.16) 1px,transparent 1.2px);background-size:22px 22px;overflow:hidden;display:flex;align-items:center;justify-content:center;padding:40px 40px 96px;box-sizing:border-box">'
    + cursor('Me', 'left:470px;top:72px', '#2B4BFF') + cursor('UX researcher', 'left:64px;top:404px', '#121212', left=True)
    + quote + '</div>'
    '<div style="display:grid;grid-template-rows:minmax(0,1.35fr) minmax(0,1fr);gap:1px;background:rgba(0,0,0,.12)">'
    '<div style="background:#F6F6F3;padding:40px 40px 44px;display:flex;flex-direction:column">'
    '<span style="display:block;font-size:12px;line-height:16px;font-weight:500;letter-spacing:1px;text-transform:uppercase;color:#55574F">04 · Listening to students</span>'
    '<h3 style="margin:16px 0 0;font-weight:500;font-size:44px;line-height:50px;letter-spacing:-1.2px;text-wrap:pretty;color:#121212;max-width:520px">So we asked students what they liked and disliked about AI</h3></div>'
    '<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px;background:rgba(0,0,0,.12)">'
    + FACT.format(i=ICON_CHAT, t='Our UX researcher’s study on how students feel about AI help')
    + FACT.format(i=ICON_PPL, t='My interviews with teachers on what frustrates students')
    + '</div></div></div>')
assert balanced(block04)

block05 = (
    '<div style="margin:0 -40px;background:#121212;padding:120px 40px;text-align:center">'
    '<span style="display:block;font-size:12px;line-height:16px;font-weight:500;letter-spacing:1px;text-transform:uppercase;color:#A9AAA3">05 · The problem behind it</span>'
    '<h3 style="margin:16px auto 0;font-weight:500;font-size:64px;line-height:1.06;letter-spacing:-1.8px;text-wrap:pretty;color:#F6F6F3;max-width:900px">They wanted to understand, <em style="font-family:\'Instrument Serif\',serif;font-style:italic;font-weight:400;color:#6F8BFF;">without being judged</em></h3>'
    '<p style="margin:24px auto 0;max-width:560px;font-size:17px;line-height:26px;color:#C9CAC3;text-wrap:pretty">The flow data, our Lower Grades research, our UX researcher’s study and my teacher interviews all pointed the same way: students want help without the frustration and judgement they know from school.</p></div>')
# Option A (18 Dec): no separate research step. The data step (03) shows what students did; this panel says why,
# naming its sources, with the student quote on its left (the original layout).
dark = one(dark, 'They didn’t want to copy. They wanted to&nbsp;<em style="font-family:\'Instrument Serif\',serif;font-style:italic;font-weight:400;color:#6F8BFF;">understand</em>',
           'They didn’t want a plain solution. They wanted to understand, <em style="font-family:\'Instrument Serif\',serif;font-style:italic;font-weight:400;color:#6F8BFF;">without being judged</em>')
process = process[:d] + dark + '</div></div></section>'

# ---- 4 solution
solution = one(solution, 'Watch how it supports students from the moment they get stuck to the days after.',
               'Students wanted to understand, not copy. So myAI now teaches step by step, learns each student’s week and checks in before tests.')
solution = one(solution, '>2-day AI use in week 1<', '>AI use in week 1<')
solution = one(solution, 'and students choose which ones they get.', 'and students choose which check-ins they get.')
# Step 03: blue Home of AI (canvas board "Steps 02–03", version B) in the page's phone frame
k = solution.index('The new Home of AI: the tutor at the center')
f = solution.rfind('<figure', 0, k)
kp0 = solution.index('<div class="kp">', f)
kp1 = solution.rindex('<figcaption', 0, k)
assert balanced(solution[kp0:kp1])
wi = W11.index('B · Plus the check-in as a thread')
wf = W11.rfind('<figure', 0, wi)
scr0 = W11.index('<div style="position:relative;width:100%;height:100%;border-radius:39px', wf)
scr1 = W11.rindex('</div></div><figcaption', 0, wi) + len('</div>')
screen = W11[scr0:scr1]
assert balanced(screen), (screen.count('<div'), screen.count('</div>'))
screen = screen.replace('border-radius:39px;corner-shape:superellipse(1.5);', '', 1)
newphone = ('<div class="kp"><div class="ks"><div style="position:absolute;left:0;top:0;width:266px;height:566px;'
            'transform:scale(.9248);transform-origin:0 0">' + screen + '</div></div></div>')
solution = solution[:kp0] + newphone + solution[kp1:]
# Step 03 home screen (19 Dec handoff, board KnHomeItE8): the same phone frame, the new screen inside it
e0 = E8.index('<div class="kp">')
d = 0
for m in re.finditer(r'<div\b|</div>', E8[e0:]):
    d += 1 if m.group() == '<div' else -1
    if d == 0:
        e1 = e0 + m.end(); break
newhome = E8[e0:e1]
assert 'Welcome to Knowunity' in newhome and 'Repeat your English vocab' in newhome
k = solution.index(newphone)
solution = solution[:k] + newhome + solution[k + len(newphone):]
# Step 02 (19 Dec handoff, board KnS2W5): the check-in widget types its question, a day gets picked and it slides
# into its slot on the home screen; 9s loop. Only the board's 760x600 stage is used, cropped to the 500px the phone
# and the widget take, so the phone sits in the middle of the blue block (phones: see kn_case.css, from KnS2W5M)
w0 = W5.index('<div style="position:absolute;left:252px;top:40px;width:760px;height:600px;transform:scale(1.0);transform-origin:0 0">')
w0 = W5.index('>', w0) + 1
w1 = W5.rindex('</div></div>\n</x-dc>')
stage = W5[w0:w1]
assert balanced(stage), (stage.count('<div'), stage.count('</div>'))
css = W5[W5.index('@keyframes knPop'):W5.index('</style>', W5.index('@keyframes knPop'))]
# reduced motion: the end state (the widget in its slot, Thursday picked) instead of the first frame
css += ('\n@media (prefers-reduced-motion: reduce){.wslot{transform:translate(108.1px,43.9px) scale(.8138)}'
        '.wch{background:#2B4BFF!important;color:#fff!important}.wsl{box-shadow:none!important;background:none!important}}')
k = solution.index('Learns about each student')
b1 = solution.rindex('<div class="k3"', 0, k)
d = 0
for m in re.finditer(r'<div\b|</div>', solution[b1:]):
    d += 1 if m.group() == '<div' else -1
    if d == 0:
        b2 = b1 + m.end(); break
assert 'When is your next Maths exam?' in solution[b1:b2]
solution = solution[:b1] + '<style>' + css + '</style><div class="kw5" style="position:relative;width:500px;height:600px;flex-shrink:0">' + stage + '</div>' + solution[b2:]

# Step 03 numbers: same size and gap as Steps 01-02
k3 = solution.index('Turns into a learning companion')
tail = solution[k3:]
tail = tail.replace("font-size:44px;line-height:44px;color:#2B4BFF", "font-size:72px;line-height:72px;color:#2B4BFF")
tail = tail.replace('<div style="display:flex;gap:48px">', '<div style="display:flex;gap:32px">', 1)
solution = solution[:k3] + tail

# Step 02 MVP phone: Hannes' real MVP answer screen (screenshot) instead of the built mock (18 Dec)
mv0 = process.index('<div style="position:relative;width:100%;height:100%;border-radius:39px;corner-shape:superellipse(1.5);overflow:hidden;background:linear-gradient(#000 0 240px,#FFFFFF 240px)">')
depth = 0
for m in re.finditer(r'<div\b|</div>', process[mv0:]):
    depth += 1 if m.group() == '<div' else -1
    if depth == 0:
        mv1 = mv0 + m.end(); break
# the MVP frame gets a wrapper that carries its position (19 Dec): on browsers without corner-shape the frame's smooth
# corners are a mask, which would cut off its own shadow, so the shadow moves to the wrapper there (CASE_M)
fr0 = process.rfind('<div style="align-self:flex-start;margin-top:56px;margin-right:60px;transform:rotate(-2deg);', 0, mv0)
assert fr0 > 0 and process.index('>', fr0) + 1 == mv0, 'MVP frame'
process = (process[:fr0] + '<div style="align-self:flex-start;margin-top:56px;margin-right:60px;transform:rotate(-2deg);flex-shrink:0">'
           + process[fr0:mv0].replace('align-self:flex-start;margin-top:56px;margin-right:60px;transform:rotate(-2deg);', '', 1) + process[mv0:])
_shift = len('<div style="align-self:flex-start;margin-top:56px;margin-right:60px;transform:rotate(-2deg);flex-shrink:0">') - len('align-self:flex-start;margin-top:56px;margin-right:60px;transform:rotate(-2deg);')
mv0 += _shift; mv1 += _shift
assert process[mv1:mv1 + 6] == '</div>'
process = process[:mv1 + 6] + '</div>' + process[mv1 + 6:]
process = (process[:mv0] + '<div style="position:relative;width:100%;height:100%;border-radius:39px;corner-shape:superellipse(1.5);overflow:hidden;background:#0B0B0C">'
           '<img src="/_blob/348f911e665c2ba10a2d790cc0476d96" alt="Homework scanner MVP: the answer, with follow-ups for step-by-step, shorter or simpler terms" '
           'style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top;display:block">'
           # dynamic island (19 Dec): the screenshot has none; same island as the other phones, scaled to this 266px screen
           '<div style="position:absolute;top:8px;left:50%;margin-left:-43px;width:86px;height:24px;border-radius:999px;background:#000;z-index:5"></div></div>' + process[mv1:])
# ---- 5 cursor tags: roles, not names
names = {'Benedict': 'CEO', 'Leon': 'PM', 'Linda': 'UX researcher', 'Hannes': 'Me'}
def roles(x):
    for a, b in names.items():
        x = re.sub(r'(font-weight:600[^"]*">)' + a + '</span>', r'\g<1>' + b + '</span>', x)
    return x
hero, status, process, solution = map(roles, (hero, status, process, solution))

# ---- 6 next up -> Aleph Alpha (1 Jan; Aliado before). build_site's next_up() turns this into the picture row
an = ab.index('class="nxt"'); s0 = ab.rfind('<section', 0, an); s1 = ab.index('</section>', an) + 10
nxt = ab[s0:s1].replace('href="MainV12.dc.html"', 'href="../aleph-alpha/"').replace('>Back to all work<', '>Aleph Alpha<')

# ---- assemble
root = ab[:ab.index('<header')]
header = ab[ab.index('<header'):ab.index('</header>') + 9]
footer = ab[ab.index('<section id="contact"'):]
newbody = root + header + hero + status + process + solution + nxt + footer

def tag(x):
    x = x.replace('<div style="margin:0 -40px;display:grid;grid-template-columns:1fr 1fr', '<div class="kg" style="margin:0 -40px;display:grid;grid-template-columns:1fr 1fr')
    x = re.sub(r'<div style="(position:relative;(?:height:100%;)?background-color:#EFEEE9;background-image)', r'<div class="kv" style="\1', x)
    x = x.replace('<div style="position:relative;background:#D6D6D2;order:-1', '<div class="kv" style="position:relative;background:#D6D6D2;order:-1')
    x = x.replace('<div style="margin:0 -40px;position:relative;background-color:#EFEEE9', '<div class="kgoal" style="margin:0 -40px;position:relative;background-color:#EFEEE9')
    x = re.sub(r'<div style="(height:680px;background:#DCE4FE)', r'<div class="kblue" style="\1', x)
    x = x.replace('<div style="margin:72px -40px 0">', '<div class="khero" style="margin:72px -40px 0">')
    x = re.sub(r'<div style="(display:flex;gap:32px)">(?=<div style="display:flex;flex-direction:column;gap:4px"><span style="font-family:\'Instrument Serif\')', r'<div class="kstat" style="\1">', x)
    return x
newbody = tag(newbody)
# Step 02: my own cursor next to the MVP note (18 Dec)
_mvp = 'Built fast and rough: scan, get the answer</p></div>'
assert newbody.count(_mvp) == 1
# solution phones: no captions, the screens speak for themselves (18 Dec)
for _cap in ('Scan, then get an explanation', 'Work through it step by step', 'Finish and celebrate'):
    assert newbody.count('<figcaption>' + _cap + '</figcaption>') == 1, _cap
    newbody = newbody.replace('<figcaption>' + _cap + '</figcaption>', '')
# PM cursor on the hypothesis note (step 01), 18 Dec
_hyp = '>Help with homework, a daily task, and students come back more often</p></div>'
assert newbody.count(_hyp) == 1
newbody = newbody.replace(_hyp, _hyp + '<div aria-hidden="true" style="position:absolute;left:548px;top:118px;display:flex;flex-direction:row-reverse;align-items:flex-start;gap:2px;z-index:3"><svg width="16" height="18" viewBox="0 0 16 18" style="transform:scaleX(-1)"><path d="M1 1L14 9L8 10.5L5 17Z" fill="#55574F" stroke="#fff" stroke-width="1.2" stroke-linejoin="round"></path></svg><span style="margin-top:12px;background:#55574F;color:#fff;border-radius:10px;padding:2px 8px;font-size:12px;font-weight:600">PM</span></div>')
newbody = newbody.replace(_mvp, _mvp + '<div aria-hidden="true" style="position:absolute;right:64px;top:214px;z-index:2;display:flex;align-items:flex-start;gap:2px"><svg width="16" height="18" viewBox="0 0 16 18"><path d="M1 1L14 9L8 10.5L5 17Z" fill="#2B4BFF" stroke="#fff" stroke-width="1.2" stroke-linejoin="round"></path></svg><span style="margin-top:12px;background:#2B4BFF;color:#fff;border-radius:10px;padding:2px 8px;font-size:12px;font-weight:600">Me</span></div>')
for c in ('kg', 'kv', 'kgoal', 'kblue', 'khero', 'kstat'):
    print(c, newbody.count('class="' + c + '"'))
leftover = ' '.join(re.findall(r'>(Benedict|Leon|Linda|Hannes)<', newbody))
assert not leftover, leftover

title = 'Knowunity · Hannes Maurer'
js = AL[AL.index('<script type="text/x-dc"'):]
js = re.sub(r'data-props=\'[^\']*\'', 'data-props=\'{"$preview":{"width":1440,"height":9000}}\'', js, count=1)
out = (AL[:AL.index('<x-dc>')] + '<x-dc>\n<helmet>' + helm(AL) + helm(W9).replace('<title>', '<!--t-->').replace('</title>', '<!--/t-->') + '</helmet>' + newbody + '</x-dc>\n' + js)
out = re.sub(r'<title>.*?</title>', '<title>' + title + '</title>', out, count=1)
# hero parallax at half strength (Hannes' edit in the preview, 17 Dec)
for a_, b_ in (('translate:0 60px', 'translate:0 30px'), ('translate:0 -120px', 'translate:0 -60px'),
               ('translate:0 -220px', 'translate:0 -110px'), ('translate:0 -320px', 'translate:0 -160px')):
    assert out.count(a_) == 1, a_
    out = out.replace(a_, b_)
# ---- consistency with Aliado (17 Dec audit)
def rep(o, a_, b_, expect=None):
    n = o.count(a_)
    assert n and (expect is None or n == expect), (a_, n)
    return o.replace(a_, b_)
out = rep(out, 'rgba(0,0,0,.12)', 'rgba(0,0,0,.1)')
out = rep(out, "font-family:'Instrument Serif',serif", "font-family:'New York',ui-serif,'Instrument Serif',Georgia,serif")
# the canvas export also wrote the family HTML-escaped and with spaces (the process heading's "the problem behind") (21 Dec)
out = out.replace('font-family: &quot;Instrument Serif&quot;, serif;', "font-family:'New York',ui-serif,'Instrument Serif',Georgia,serif;")
out = rep(out, 'width="48" height="48" aria-hidden="true" fill="none" stroke="#8A8B84"', 'width="32" height="32" aria-hidden="true" fill="none" stroke="#8A8B84"', 4)
out = rep(out, 'font-size:17px;line-height:26px;font-weight:400;color:#55574F', 'font-size:17px;line-height:26px;font-weight:400;color:#3E4039')
out = rep(out, 'font-size:56px;line-height:56px;color:#2B4BFF', 'font-size:72px;line-height:72px;color:#2B4BFF')
out = rep(out, '<span style="font-size:15px;line-height:22px;color:#55574F">', '<span style="font-size:17px;line-height:26px;color:#3E4039">')
out = rep(out, 'margin-top:6px;font-size:17px;line-height:26px;font-weight:500;color:#121212', 'margin-top:6px;font-size:17px;line-height:26px;font-weight:400;color:#3E4039')
# hero visual edge to edge, like Aliado
out = rep(out, '<div class="khero" style="margin:72px -40px 0">', '<div class="khero" style="position:relative;margin:72px 0 0 calc(50% - 50vw);width:100vw">', 1)
# hero 30% taller, composition centred (17 Dec)
out = rep(out, 'height:640px;position:relative;overflow:hidden;background:#DCE4FE', 'height:832px;position:relative;overflow:hidden;background:#DCE4FE', 1)
out = rep(out, 'position:absolute;left:50%;top:-1px;width:1000px;height:600px;margin-left:-500px', 'position:absolute;left:50%;top:95px;width:1000px;height:600px;margin-left:-500px', 1)
# eyebrow: keep the product name's own casing (not "MYAI")
out = rep(out, '>Knowunity MYAI<', '>Knowunity · <span style="text-transform:none;letter-spacing:.2px">myAI</span><', 1)
# Step 03 numbers count up like Steps 01-02 (Hannes' edit in the preview, 17 Dec)
out = rep(out, '.cu::after{--n:var(--to);counter-reset:n var(--n);content:counter(n) "%"}\n',
          '.cu::after{--n:var(--to);counter-reset:n var(--n);content:counter(n) "%"}\n'
          "@property --w{syntax:'<integer>';inherits:false;initial-value:0}\n"
          "@property --f{syntax:'<integer>';inherits:false;initial-value:0}\n"
          '.cu.cu-d::after{--w:calc((var(--n) - 5) / 10);--f:calc(var(--n) - var(--w) * 10);counter-reset:w var(--w) f var(--f);content:"+" counter(w) "." counter(f) "%"}\n', 1)
NUM = "font-family:'New York',ui-serif,'Instrument Serif',Georgia,serif;font-style:italic;font-size:72px;line-height:72px;color:#2B4BFF"
out = rep(out, '<span style="' + NUM + '">+6.5%</span>', '<span style="' + NUM + ';--to:65" class="cu cu-d" aria-label="+6.5%"></span>', 1)
out = rep(out, '<span style="' + NUM + '">+50%</span>', '<span style="' + NUM + ';--to:50" class="cu cu-p" aria-label="+50%"></span>', 1)
# fact cells: icon on top, text at the bottom (Aliado's cell layout)
out = re.sub(r'padding:28px 40px 32px;display:flex;flex-direction:column;justify-content:flex-end', 'padding:28px 40px 32px;display:flex;flex-direction:column;justify-content:space-between;gap:24px', out)
# stat numbers 56px (17 Dec: 72 felt massive)
out = rep(out, 'font-size:72px;line-height:72px;color:#2B4BFF', 'font-size:56px;line-height:56px;color:#2B4BFF')
# slight parallax on every visual block (rule): the shared case CSS drifts children of [data-px]
out = out.replace('<div class="kv" style="position:relative;background-color', '<div class="kv" data-px style="position:relative;background-color')
out = out.replace('<div class="kv" style="position:relative;height:100%;background-color', '<div class="kv" data-px style="position:relative;height:100%;background-color')
out = rep(out, '<div style="position:absolute;inset:0;background-color:#EFEEE9', '<div data-px style="position:absolute;inset:0;background-color:#EFEEE9', 1)
out = out.replace('<div class="kblue" style=', '<div class="kblue" data-px style=').replace('<div class="kgoal" style=', '<div class="kgoal" data-px style=')
# hero (19 Dec): the illustration is centred on the phone (its centre sits 321px into the 1000x600 stage), so it stays in the
# middle whatever the hero's height (phones use a shorter hero); its pieces drift like every other visual
out = rep(out, '<div style="position:absolute;left:50%;top:95px;width:1000px;height:600px;margin-left:-500px">', '<div data-px style="position:absolute;left:50%;top:calc(50% - 321px);width:1000px;height:600px;margin-left:-500px">', 1)
# Step 01: drop the weak 15% stat (17 Dec)
out = re.sub(r'<div style="display:flex;flex-direction:column;gap:4px"><span style="[^"]*--to:15" class="cu" aria-label="15%"></span><span style="[^"]*">finished all 10–12 steps</span></div>', '', out)
assert 'finished all 10–12 steps' not in out
# impact numbers (19 Dec): the CSS-only count-up (scroll timeline + style queries) breaks on iOS Safari. The number is
# now plain text again and js/countup.js animates it, like every impact number on every case page
out, _n = re.subn(r'<span style="([^"]*);--to:[\d.]+" class="cu[^"]*" aria-label="([^"]*)"></span>', r'<span class="cu" style="\1">\2</span>', out)
assert _n == 6, _n
# no captions inside the visuals (19 Dec): the step text says it; the phones stand on their own
out, _n = re.subn(r'<figcaption>[^<]*</figcaption>', '', out)
assert _n == 2, _n   # 4 until the step 02 phones (and their captions) gave way to the widget board
# 19 Dec: step 02 keeps only +25% (the +10% went)
out, _n = re.subn(r'<div style="display:flex;flex-direction:column;gap:4px"><span class="cu"[^>]*>\+10%</span><span[^>]*>AI use 2\+ days a week</span></div>', '', out)
assert _n == 1, _n
# 19 Dec: a solution step with two numbers shows them as two tiles split by a 1px divider, like the process steps' fact tiles
_kid = r'<div style="display:flex;flex-direction:column;gap:4px">(<span[^>]*>[^<]*</span><span[^>]*>[^<]*</span>)</div>'
_cell = re.compile(r'<div style="background:#F6F6F3;padding:72px 40px 40px;display:flex;flex-direction:column;justify-content:flex-start;gap:32px"><div class="kstat" style="display:flex;gap:32px">' + _kid + '(?:' + _kid + ')?</div></div>')
_tile = '<div class="ctile" style="background:#F6F6F3;padding:28px 40px 32px;display:flex;flex-direction:column;justify-content:flex-end;gap:4px">%s</div>'
def _tiles(m):
    ks = [g for g in m.groups() if g]
    return '<div style="background:#E5E5E2;display:grid;grid-template-columns:' + ('1fr 1fr' if len(ks) == 2 else '1fr') + ';gap:1px">' + ''.join(_tile % k for k in ks) + '</div>'
out, _n = _cell.subn(_tiles, out)
assert _n == 3, _n
# plain wording: "plain AI chat", not "ChatGPT wrapper" (19 Dec)
out = out.replace('a simple ChatGPT wrapper', 'a plain AI chat').replace('ChatGPT wrapper', 'plain AI chat')
# widget glow (29 Dec): Safari clipped the blurred avatar behind the check-in widgets to a square box, not to the
# card's rounded corners, so a dark edge showed on the right. The glow now sits in its own rounded clip
out, _n = re.subn(r'(<img aria-hidden="true" alt="" src="/_blob/[0-9a-f]{32}" style="position:absolute;z-index:-1;right:-70px;top:-60px;[^"]*">)',
                  r'<span aria-hidden="true" style="position:absolute;inset:0;z-index:-1;border-radius:20px;overflow:hidden;clip-path:inset(0 round 20px);display:block">\1</span>', out)
assert _n == 2, _n
# rule (29 Dec): the description links the company's website
out = rep(out, 'I helped turn Knowunity, a notes app', 'I helped turn <a href="https://knowunity.com" target="_blank" rel="noopener" style="color:#2B4BFF;text-decoration:none">Knowunity</a>, a notes app', 1)
# rule (29 Dec): every text wraps 'pretty' (no lone word on the last line), never 'balance'
out = out.replace('text-wrap:balance', 'text-wrap:pretty')
for p in (os.path.join(PAGES, 'KnowunityCase.dc.html'),):
    open(p, 'w').write(out)
print('ok', len(out))

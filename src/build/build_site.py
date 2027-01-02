import re, os, glob
# Paths are relative to the repo: src/pages holds the page sources, the repo root is what GitHub Pages serves.
ROOT=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
PF=ROOT+'src/pages/'; OUT=ROOT; GEN=ROOT+'src/build/'
ext={os.path.basename(p).split('.')[0]:os.path.basename(p) for p in glob.glob(OUT+'assets/*')}
def ext_links(s):
    return re.sub(r'<a (?![^>]*target=)([^>]*href="https?://[^"]*"[^>]*)>', r'<a target="_blank" rel="noopener" \1>', s)
def tilewin(s):
    # home flip cards: tiles are a third/quarter of the card plus 1px (to hide seams), so a
    # window of 300%/-100% is 3px too wide and shifts 1px per column. Size it from the card.
    if 'width:calc(33.3333% + 1px);height:calc(25.0000% + 1px)' not in s: return s
    def f(m):
        c,r=-int(m.group(1))//100,-int(m.group(2))//100
        return (f'left:calc({-100*c}% + {c}px);top:calc({-100*r}% + {r}px);'
                'width:calc(300% - 3px);height:calc(400% - 4px)')
    return re.sub(r'left:(-?\d+)%;top:(-?\d+)%;width:300%;height:400%',f,s)
def fix_blobs(s, prefix):
    s=tilewin(ext_links(s))
    return re.sub(r'/_blob/([0-9a-f]{32})', lambda m: prefix+'assets/'+ext[m.group(1)], s)
def split(path):
    s=open(path).read()
    helmet=s[s.index('<helmet>')+8:s.index('</helmet>')]
    body=s[s.index('</helmet>')+9:s.index('</x-dc>')]
    title=re.search(r'<title>(.*?)</title>',s).group(1)
    js=s[s.index('class Component extends DCLogic'):s.rindex('</script>')]
    return title,helmet,body,js
PH_ENV='M224,48H32a8,8,0,0,0-8,8V192a16,16,0,0,0,16,16H216a16,16,0,0,0,16-16V56A8,8,0,0,0,224,48ZM203.43,64,128,133.15,52.57,64ZM216,192H40V74.19l82.59,75.71a8,8,0,0,0,10.82,0L216,74.19V192Z'
PH_LI='M216,24H40A16,16,0,0,0,24,40V216a16,16,0,0,0,16,16H216a16,16,0,0,0,16-16V40A16,16,0,0,0,216,24Zm0,192H40V40H216V216ZM96,112v64a8,8,0,0,1-16,0V112a8,8,0,0,1,16,0Zm88,28v36a8,8,0,0,1-16,0V140a20,20,0,0,0-40,0v36a8,8,0,0,1-16,0V112a8,8,0,0,1,15.79-1.78A36,36,0,0,1,184,140ZM100,84A12,12,0,1,1,88,72,12,12,0,0,1,100,84Z'
ARW='<svg viewBox="0 0 24 24" aria-hidden="true" style="width:14px;height:14px;display:block" fill="none" stroke="currentColor" stroke-width="3.2"><path d="M1.5 12H20.2M13 4.8L20.2 12L13 19.2"/></svg>'
def abar(label, href):
    TB=' target="_blank" rel="noopener"'  # (no backslashes inside f-string expressions: keeps the build running on Python 3.9)
    ic=lambda d,a,h: f'<a class="ab-s" href="{h}" aria-label="{a}"{TB if h.startswith("http") else ""}><svg viewBox="0 0 256 256" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="{d}"/></svg></a>'
    return (f'<nav id="abar" aria-label="Quick actions"><div class="ab-in">'
            + ic(PH_ENV,'Email','mailto:hannes@designspace.studio') + ic(PH_LI,'LinkedIn','https://www.linkedin.com/in/hannes-m/')
            + f'<a class="ab-main" href="{href}"><span id="abLabel">{label}</span>{ARW}</a></div></nav>')
ABAR_CSS='''
/* rule (29 Dec): all text wraps 'pretty'; it is inherited, so this covers every element without its own setting */
html{text-wrap:pretty}
/* centred section headings balance their lines instead (1 Jan): pretty fills the first line and leaves a short second one */
[style*="text-align:center"] :is(h1,h2),[style*="text-align: center"] :is(h1,h2),:is(h1,h2)[style*="text-align:center"],h2[style*="margin:16px auto"],.nu-hd h2{text-wrap:balance!important}
/* iOS: no text autosizing. Visuals scaled with zoom (home cards, note stages) would otherwise get their small text enlarged and wrapped */
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
/* one italic serif everywhere (19 Dec): New York switches to its thin display cut from ~60px up, so large italics
   looked lighter than the 44px ones. Every italic from 36px up uses the 44px optical size. */
[style*="New York"]:not([style*="font-size:1"]):not([style*="font-size:2"]){font-variation-settings:"opsz" 44}
[style*="New York"] [style*="apple-system"]{font-variation-settings:normal}
html{scroll-behavior:smooth}@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}section[id],article[id]{scroll-margin-top:64px}
header{box-shadow:inset 0 1px 0 var(--seam,rgba(0,0,0,.1))}
.rails::before,.rails::after{background:var(--seam,rgba(0,0,0,.1))!important}
@media (min-width:761px) and (max-width:1439px){[style*="font-size:44px;line-height:50px"]{font-size:clamp(30px,3.05vw,44px)!important;line-height:1.14!important}[style*="font-size:clamp(40px,4.6vw,64px)"]{font-size:clamp(46px,4.6vw,64px)!important}}
@media (min-width:761px) and (max-width:1279px){[style*="max-width:1200px"],[style*="max-width:1184px"],[style*="max-width: 1200px"]{margin-left:24px!important;margin-right:24px!important}[style*="max-width:1184px"][style*="border-left:1px"],[style*="max-width:1200px"][style*="border-left:1px"]{margin-left:23px!important;margin-right:23px!important}}
@media (min-width:761px){#knVis{container-type:inline-size}#knVis [style*="left:96px;top:150px"],#knVis [style*="left:166px;top:430px"]{margin-left:calc(max(0px,(632px - 100cqw) / 2 / .9 * .5))}#knVis [style*="right:110px;top:210px"]{margin-right:calc(max(0px,(632px - 100cqw) / 2 / .9 * .5))}@container (max-width:631px){#knVis>span[style*="right:32px;bottom:32px"]{right:24px!important;bottom:24px!important}}#knVis>span[style*="right:32px;bottom:32px"] img{height:clamp(32px,calc((50cqw - 126px - 24px - 8px) * .4),44px)!important}}
@media (min-width:761px){#contact>div{padding-top:40px!important;padding-bottom:20px!important}#contact>div>div:last-child{margin-top:48px!important;padding-top:21px!important}}
@media (min-width:761px){.bleed[style*="height:540px"]{height:auto!important;min-height:540px}.bleed[style*="height:540px"] [style*="grid-template-rows:minmax(0,1.35fr)"]{grid-template-rows:1.35fr 1fr!important}}
[style*="margin-top:auto;padding-bottom:40px"]>div:first-child{line-height:1!important}
#abar{display:none}.mnav-btn,#mnav{display:none}
@media (max-width:760px){
 #abar{display:block;position:fixed;left:0;right:0;bottom:0;z-index:30;background:#F6F6F3;border-top:1px solid #DDDDDA;transform:translateY(0);transition:transform .35s cubic-bezier(.2,.8,.2,1),background-color .4s,border-color .4s}
 #abar.hide{transform:translateY(100%);background-color:transparent!important;border-color:transparent!important}
 /* a hidden bar must not tint the browser's bottom bar (2 Jan): iOS Safari/Arc sample fixed elements at the bottom edge, so it turns see-through once it has slid away */
 #abar.hide .ab-in{visibility:hidden;transition:visibility 0s .35s}
 #abar .ab-in,#abar .ab-s,#abar .ab-main{transition:background-color .4s,color .4s,border-color .4s}
 #abar .ab-in{margin:0;height:calc(56px + env(safe-area-inset-bottom));display:flex;align-items:stretch}
 #abar .ab-s{width:64px;display:flex;align-items:center;justify-content:center;padding-bottom:env(safe-area-inset-bottom);box-sizing:border-box;border-right:1px solid #DDDDDA;color:#121212}
 #abar .ab-main{flex:1;display:flex;align-items:center;justify-content:space-between;padding:0 20px env(safe-area-inset-bottom);box-sizing:border-box;background:#121212;color:#F6F6F3;font:600 15px/22px -apple-system,BlinkMacSystemFont,"SF Pro Text",Inter,system-ui,sans-serif;text-decoration:none}
 #abar.inv{background:#121212;border-color:#33342F}#abar.inv .ab-in,#abar.inv .ab-s{border-color:#33342F}#abar.inv .ab-s{color:#F6F6F3}#abar.inv .ab-main{background:#F6F6F3;color:#121212}
 #toTop{display:none!important}
 header{box-shadow:inset 0 1px 0 var(--seam,rgba(0,0,0,.1))}
 .mnav-btn,#mnav{display:flex}#mnav{display:block}

 .mnav-btn{display:flex;align-items:center;justify-content:center;width:64px;align-self:stretch;margin-right:-16px;border:0;border-left:1px solid var(--seam,#DDDDDA);background:none;color:inherit;cursor:pointer;padding:0}
 .mnav-btn i{display:block;width:20px;height:1.5px;background:currentColor;position:relative;transition:transform .3s,background-color .3s}
 .mnav-btn i::before,.mnav-btn i::after{content:"";position:absolute;left:0;width:20px;height:1.5px;background:currentColor;transition:transform .3s,top .3s}
 .mnav-btn i::before{top:-6px}.mnav-btn i::after{top:6px}
 .mnav-open .mnav-btn i{background:transparent}.mnav-open .mnav-btn i::before{top:0;transform:rotate(45deg)}.mnav-open .mnav-btn i::after{top:0;transform:rotate(-45deg)}
 #mnav{position:fixed;left:0;right:0;top:64px;z-index:9;border-bottom:1px solid var(--seam,#DDDDDA);transform:translateY(-8px);opacity:0;pointer-events:none;transition:opacity .25s,transform .25s}
 .mnav-open #mnav{opacity:1;transform:none;pointer-events:auto}
 #mnav a{display:flex;justify-content:space-between;align-items:center;margin:0 12px;padding:18px 16px;border-left:1px solid var(--seam,#DDDDDA);border-right:1px solid var(--seam,#DDDDDA);border-top:1px solid var(--seam,#DDDDDA);font:600 28px/34px -apple-system,BlinkMacSystemFont,"SF Pro Display",Inter,system-ui,sans-serif;letter-spacing:-.7px;text-decoration:none;color:inherit}
 #mnav a:first-child{border-top:0}
 #abar .ab-main svg{transition:transform .3s}#abar .ab-main.down svg{transform:rotate(90deg)}
 body{padding-bottom:calc(57px + env(safe-area-inset-bottom))}
}'''
ABAR_JS='''

(function(){var mq=matchMedia('(max-width:760px)'),st=document.createElement('style');document.head.appendChild(st);var tiles=[];document.querySelectorAll('#work article,#now article').forEach(function(a,n){var t=a.querySelector('[style*="grid-row:span 2;background"]');if(t){t.setAttribute('data-fit',n);tiles.push(t);}});
function fit(){var css='',prev=st.textContent;document.documentElement.classList.add('fitm');st.textContent='';if(mq.matches)tiles.forEach(function(t){var cs=t.querySelectorAll('[style*="padding:40px 40px 0"]'),need=0,cta=[].filter.call(t.querySelectorAll('a.cta-rise'),function(x){return getComputedStyle(x).display!=='none'})[0],ch=cta?cta.offsetHeight:0;
[cs[0],cs[1]].forEach(function(c){if(!c)return;var b=0;[].forEach.call(c.children,function(k){b=Math.max(b,k.offsetTop+k.offsetHeight);});var back=/behind/i.test(c.textContent);need=Math.max(need,back?b+28+ch:b);});
if(need)css+='[data-fit="'+t.getAttribute('data-fit')+'"]{height:'+Math.ceil(need)+'px!important}';});document.documentElement.classList.remove('fitm');st.textContent=css;if(css!==prev)window.dispatchEvent(new Event('resize'));}/* new card heights: let tilefix re-place its flip-tile windows */
window.addEventListener('resize',fit);window.addEventListener('load',fit);if(document.fonts)document.fonts.ready.then(fit);setTimeout(fit,300);fit();})();

(function(){var h=document.querySelector('#dc-root header');if(!h)return;var row=h.firstElementChild,nav=row&&row.querySelector('nav');if(!nav)return;
var b=document.createElement('button');b.className='mnav-btn';b.setAttribute('aria-label','Menu');b.setAttribute('aria-expanded','false');b.innerHTML='<i></i>';row.appendChild(b);
var p=document.createElement('nav');p.id='mnav';p.setAttribute('aria-label','Sections');
[].forEach.call(nav.querySelectorAll('a'),function(a){var c=document.createElement('a');c.href=a.getAttribute('href');c.innerHTML=a.textContent+'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="3"><path d="M1.5 12H20.2M13 4.8L20.2 12L13 19.2"/></svg>';p.appendChild(c);});
document.body.appendChild(p);var R=document.documentElement;
function set(o){R.classList.toggle('mnav-open',o);b.setAttribute('aria-expanded',o?'true':'false');if(o){var cs=getComputedStyle(h);p.style.background=cs.backgroundColor;p.style.color=cs.color;p.style.setProperty('--seam',getComputedStyle(row).borderLeftColor);}}
b.addEventListener('click',function(e){e.stopPropagation();set(!R.classList.contains('mnav-open'));});
p.addEventListener('click',function(e){if(e.target.closest('a'))set(false);});
document.addEventListener('click',function(e){if(R.classList.contains('mnav-open')&&!p.contains(e.target))set(false);});
window.addEventListener('scroll',function(){if(R.classList.contains('mnav-open')&&Math.abs(scrollY-(window.__my||scrollY))>40)set(false);},{passive:true});
b.addEventListener('click',function(){window.__my=scrollY;});})();
(function(){var b=document.getElementById('abar');if(!b)return;var L=document.getElementById('abLabel'),A=b.querySelector('.ab-main'),Z=window.ABAR_ZONES||[],D={l:L.textContent,h:A.getAttribute('href')};
function dark(){var y=window.innerHeight-b.offsetHeight-4,L=window.ABAR_BG||[];for(var i=0;i<L.length;i++){var e=document.querySelector(L[i]);if(!e)continue;var r=e.getBoundingClientRect();if(r.top<=y&&r.bottom>=y){var m=getComputedStyle(e).backgroundColor.match(/[\\d.]+/g);return !!(m&&(m.length<4||+m[3]!==0)&&(+m[0]+ +m[1]+ +m[2])/3<80);}}return false;}
var lastY=window.scrollY||0;function u(){var vh=window.innerHeight,mid=vh*0.5,l=D.l,h=D.h,sy=window.scrollY||0;if(sy<40||sy<lastY-6)b.classList.remove('hide');else if(sy>lastY+6)b.classList.add('hide');if(Math.abs(sy-lastY)>6)lastY=sy;for(var i=0;i<Z.length;i++){var e=document.querySelector(Z[i][0]);if(!e)continue;var r=e.getBoundingClientRect();if(r.top<mid&&r.bottom>mid){l=Z[i][1];h=Z[i][2];}}if(L.textContent!==l)L.textContent=l;A.classList.toggle('down',h.charAt(0)==='#');if(A.getAttribute('href')!==h)A.setAttribute('href',h);b.classList.toggle('inv',dark());}
var q=0,t2=0;window.addEventListener('scroll',function(){if(!q)q=requestAnimationFrame(function(){q=0;u();});clearTimeout(t2);t2=setTimeout(u,800);},{passive:true});u();})();'''
def page(title, helmet, body, js_mount, prefix, extra_css='', extra_html='', extra_js=''):
    helmet=fix_blobs(helmet,prefix); body=fix_blobs(body,prefix)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="Hannes Maurer, product designer: I discover the problem behind the problem and build 0→1 products that solve it.">
{helmet}
<style>{extra_css}{ABAR_CSS}</style>
</head><body>
<script src="{prefix}js/pt.js"></script>
{body}
{extra_html}
<script src="{prefix}js/hs.js"></script>
<script src="{prefix}js/tilefix.js"></script>
<script src="{prefix}js/hdr.js"></script>
<script src="{prefix}js/video.js"></script>
<script src="{prefix}js/keydark.js"></script>
<script src="{prefix}js/parallax.js"></script>
<script src="{prefix}js/countup.js"></script>
<script>
window.ABAR_BG=['#proc'];
(function(){{if(!matchMedia('(hover:hover)').matches)return;[].forEach.call(document.querySelectorAll('.fx'),function(f){{var b=f.closest('.bleed')||f;
function zone(){{var c=f.querySelector('[style*="padding:40px 40px 36px"]');if(!c)return null;var k=[].filter.call(c.children,function(x){{return /solves it|problem behind/i.test(x.textContent)}})[0];if(!k)return null;return [k.offsetTop-14,k.offsetTop+k.offsetHeight+14];}}
f.addEventListener('mousemove',function(e){{if(b.classList.contains('sol'))return;var z=zone();if(!z)return;var r=f.getBoundingClientRect(),y=e.clientY-r.top,inz=y>=z[0]&&y<=z[1];f.classList.toggle('solz',inz);if(inz)b.classList.add('sol');}});
b.addEventListener('mouseleave',function(){{b.classList.remove('sol');f.classList.remove('solz');}});}});}})();
(function(){{var mq=matchMedia('(max-width:760px)'),st=document.createElement('style');document.head.appendChild(st);var fx=[].slice.call(document.querySelectorAll('.fx'));fx.forEach(function(f,n){{f.setAttribute('data-fx',n);}});
function fit(){{var css='';if(mq.matches)fx.forEach(function(f){{var cs=f.querySelectorAll('[style*="padding:40px 40px 36px"]'),need=0;[cs[0],cs[1]].forEach(function(c){{if(!c)return;var b=0;[].forEach.call(c.children,function(k){{b=Math.max(b,k.offsetTop+k.offsetHeight);}});need=Math.max(need,b+24);}});if(need)css+='[data-fx="'+f.getAttribute('data-fx')+'"]{{height:'+Math.ceil(need)+'px!important}}';}});st.textContent=css;}}
window.addEventListener('resize',fit);window.addEventListener('load',fit);if(document.fonts)document.fonts.ready.then(fit);setTimeout(fit,300);fit();
if(matchMedia('(hover:none)').matches)fx.forEach(function(f){{f.addEventListener('click',function(){{f.classList.toggle('on');f.blur();}});}});}})();
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href="../"],a[href="../#work"]');if(!a)return;try{{var r=new URL(document.referrer);if(r.origin===location.origin&&new URL(a.getAttribute('href'),location.href).pathname===r.pathname&&history.length>1){{e.preventDefault();history.back();}}}}catch(err){{}}}});
document.addEventListener('DOMContentLoaded',function(){{ {js_mount} }});
{ABAR_JS}
{extra_js}
</script>
</body></html>'''

# ---------------- Aliado case
title,helmet,body,js=split(PF+'AliadoCaseV12c.dc.html')
mount=js[js.index('componentDidMount() {')+len('componentDidMount() {'):js.index('renderVals()')]
mount=mount.rstrip().rstrip('}')
body=body.replace('href="MainV12.dc.html"','href="../"')
CASE_M='''
/* tile icons on phones (19 Dec): 28px, twice the 14px tried before; two tiles still fit side by side */
@media (max-width:760px){:is(.ctile,.kstat) svg,.kg :is(.ctile,.kstat) svg{width:28px!important;height:28px!important}}
/* smooth phone corners everywhere (19 Dec): browsers without corner-shape (Safari) get the same superellipse(1.5) corner
   as a mask; a mask would also cut off the frame's shadow, so there the shadow is drawn by the frame's parent */
@supports not (corner-shape:superellipse(1.5)){
 .kp{--sr:46px}.ks{--sr:37px}
 [style*="corner-shape:superellipse(1.5)"][style*="border-radius:48px"]{--sr:48px}
 [style*="corner-shape:superellipse(1.5)"][style*="border-radius:46px"]{--sr:46px}
 [style*="corner-shape:superellipse(1.5)"][style*="border-radius:44px"]{--sr:44px}
 [style*="corner-shape:superellipse(1.5)"][style*="border-radius:39px"]{--sr:39px}
 [style*="corner-shape:superellipse(1.5)"][style*="border-radius:37px"]{--sr:37px}
 [style*="corner-shape:superellipse(1.5)"][style*="border-radius:35px"]{--sr:35px}
 :is(.kp,.ks,[style*="corner-shape:superellipse(1.5)"]:is([style*="border-radius:48px"],[style*="border-radius:46px"],[style*="border-radius:44px"],[style*="border-radius:39px"],[style*="border-radius:37px"],[style*="border-radius:35px"])){-webkit-mask-box-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300' viewBox='0 0 300 300'%3E%3Cpath d='M200.0 0.0 L214.5 0.2 L223.7 0.6 L231.5 1.4 L238.5 2.4 L244.8 3.8 L250.7 5.4 L256.2 7.4 L261.3 9.7 L266.0 12.2 L270.4 15.1 L274.5 18.3 L278.3 21.7 L281.7 25.5 L284.9 29.6 L287.8 34.0 L290.3 38.7 L292.6 43.8 L294.6 49.3 L296.2 55.2 L297.6 61.5 L298.6 68.5 L299.4 76.3 L299.8 85.5 L300.0 100.0 L300.0 200.0 L299.8 214.5 L299.4 223.7 L298.6 231.5 L297.6 238.5 L296.2 244.8 L294.6 250.7 L292.6 256.2 L290.3 261.3 L287.8 266.0 L284.9 270.4 L281.7 274.5 L278.3 278.3 L274.5 281.7 L270.4 284.9 L266.0 287.8 L261.3 290.3 L256.2 292.6 L250.7 294.6 L244.8 296.2 L238.5 297.6 L231.5 298.6 L223.7 299.4 L214.5 299.8 L200.0 300.0 L100.0 300.0 L85.5 299.8 L76.3 299.4 L68.5 298.6 L61.5 297.6 L55.2 296.2 L49.3 294.6 L43.8 292.6 L38.7 290.3 L34.0 287.8 L29.6 284.9 L25.5 281.7 L21.7 278.3 L18.3 274.5 L15.1 270.4 L12.2 266.0 L9.7 261.3 L7.4 256.2 L5.4 250.7 L3.8 244.8 L2.4 238.5 L1.4 231.5 L0.6 223.7 L0.2 214.5 L0.0 200.0 L0.0 100.0 L0.2 85.5 L0.6 76.3 L1.4 68.5 L2.4 61.5 L3.8 55.2 L5.4 49.3 L7.4 43.8 L9.7 38.7 L12.2 34.0 L15.1 29.6 L18.3 25.5 L21.7 21.7 L25.5 18.3 L29.6 15.1 L34.0 12.2 L38.7 9.7 L43.8 7.4 L49.3 5.4 L55.2 3.8 L61.5 2.4 L68.5 1.4 L76.3 0.6 L85.5 0.2 L100.0 0.0Z'/%3E%3C/svg%3E") 100 / var(--sr) stretch;mask-border:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300' viewBox='0 0 300 300'%3E%3Cpath d='M200.0 0.0 L214.5 0.2 L223.7 0.6 L231.5 1.4 L238.5 2.4 L244.8 3.8 L250.7 5.4 L256.2 7.4 L261.3 9.7 L266.0 12.2 L270.4 15.1 L274.5 18.3 L278.3 21.7 L281.7 25.5 L284.9 29.6 L287.8 34.0 L290.3 38.7 L292.6 43.8 L294.6 49.3 L296.2 55.2 L297.6 61.5 L298.6 68.5 L299.4 76.3 L299.8 85.5 L300.0 100.0 L300.0 200.0 L299.8 214.5 L299.4 223.7 L298.6 231.5 L297.6 238.5 L296.2 244.8 L294.6 250.7 L292.6 256.2 L290.3 261.3 L287.8 266.0 L284.9 270.4 L281.7 274.5 L278.3 278.3 L274.5 281.7 L270.4 284.9 L266.0 287.8 L261.3 290.3 L256.2 292.6 L250.7 294.6 L244.8 296.2 L238.5 297.6 L231.5 298.6 L223.7 299.4 L214.5 299.8 L200.0 300.0 L100.0 300.0 L85.5 299.8 L76.3 299.4 L68.5 298.6 L61.5 297.6 L55.2 296.2 L49.3 294.6 L43.8 292.6 L38.7 290.3 L34.0 287.8 L29.6 284.9 L25.5 281.7 L21.7 278.3 L18.3 274.5 L15.1 270.4 L12.2 266.0 L9.7 261.3 L7.4 256.2 L5.4 250.7 L3.8 244.8 L2.4 238.5 L1.4 231.5 L0.6 223.7 L0.2 214.5 L0.0 200.0 L0.0 100.0 L0.2 85.5 L0.6 76.3 L1.4 68.5 L2.4 61.5 L3.8 55.2 L5.4 49.3 L7.4 43.8 L9.7 38.7 L12.2 34.0 L15.1 29.6 L18.3 25.5 L21.7 21.7 L25.5 18.3 L29.6 15.1 L34.0 12.2 L38.7 9.7 L43.8 7.4 L49.3 5.4 L55.2 3.8 L61.5 2.4 L68.5 1.4 L76.3 0.6 L85.5 0.2 L100.0 0.0Z'/%3E%3C/svg%3E") 100 fill / var(--sr) stretch;border-radius:0!important}
 :is(.kp,[style*="corner-shape:superellipse(1.5)"][style*="box-shadow:0 30px 60px"]){box-shadow:none!important}
 :has(>:is(.kp,[style*="corner-shape:superellipse(1.5)"][style*="box-shadow:0 30px 60px"])){filter:drop-shadow(0 22px 26px rgba(40,56,130,.2)) drop-shadow(0 2px 3px rgba(40,56,130,.12))}
}
/* key moment (19 Dec): while the "problem behind" step (.tp) crosses the middle of the screen, everything else
   on the page dims to 35%; the step itself stays as it is (it is already inverted). js/keydark.js marks the parts. */
/* 19 Dec (Hannes): the page itself goes dark around the problem step. js/keydark.js sets --kd (0 bright, 1 dark) from the
   scroll position: it starts at 20% of the step in view and is back to bright once only the last 20% is left on top. */
/* 29 Dec: every dark-moment rule only applies while html.kdon is set (js/keydark.js, while --kd > 0). Past the step
   the class goes and the page is plainly light again: iOS Safari kept one section dark when only the variable changed. */
:root{--kd:0;--kdbg:color-mix(in srgb,#121212 calc(var(--kd)*100%),#F6F6F3);--kdfg:color-mix(in srgb,#F6F6F3 calc(var(--kd)*100%),#121212);--kdln:color-mix(in srgb,#33342F calc(var(--kd)*100%),#E5E5E2)}
html.kdon body{background:var(--kdbg)!important}
html.kdon header,html.kdon #toTop,html.kdon #abar{background:var(--kdbg)!important;color:var(--kdfg)!important;border-color:var(--kdln)!important}
html.kdon header *,html.kdon #abar *{border-color:var(--kdln)!important}
html.kdon header a,html.kdon header span,html.kdon #toTop,html.kdon #abar a:not(.ab-main){color:var(--kdfg)!important}
#abar .ab-main,#abar.inv .ab-main{background:#121212!important;color:#F6F6F3!important}
#toTop svg,header svg{stroke:currentColor}
html.kdon .kdx{opacity:calc(1 - .65*var(--kd))}
html.kdon .bleed,html.kdon .bleed-t{--line:var(--kdln)!important}
html.kdon header{box-shadow:inset 0 1px 0 var(--kdln)!important}
:root{--kdmut:color-mix(in srgb,#9A9B94 calc(var(--kd)*100%),#55574F);--kdtx2:color-mix(in srgb,#C9CAC3 calc(var(--kd)*100%),#3E4039)}
html.kdon [style*="text-align:center"]>h2{color:var(--kdfg)!important}
html.kdon [style*="text-align:center"]>span[style*="text-transform:uppercase"]{color:var(--kdmut)!important}
html.kdon [style*="text-align:center"]>p{color:var(--kdtx2)!important}
html.kdon [style*="background:#121212"][style*="text-align:center"]>p{color:#F6F6F3!important}
html.kdon [style*="solid #E5E5E2"]:not(.tp *),html.kdon [style*="solid rgba(0,0,0,.1)"]:not(.tp *){border-color:var(--kdln)!important}
/* dividers inside a section (19 Dec): a full-width block's top and bottom lines run on past the rails and fade
   out towards the screen edges, like the home page's dividers (.fl, set by the build). The pseudo line also
   runs between the rails, so a block without its own border still gets its line (1 Jan) */
.fl,.flb{position:relative}
.fl::before,.fl::after,.flb::after{content:"";position:absolute;left:50%;width:100vw;margin-left:-50vw;height:1px;background:linear-gradient(90deg,transparent 0,var(--kdln) calc(50% - 600px),var(--kdln) calc(50% + 600px),transparent 100%);pointer-events:none;z-index:3}
.fl::before{top:-1px}.fl::after,.flb::after{bottom:-1px}
@media (max-width:760px){.fl::before,.fl::after,.flb::after{left:0;right:0;width:auto;margin-left:0;background:var(--kdln)}}
/* story sections 40% further apart (18 Dec): 96 -> 134px, the turning point's extra margin 64 -> 90px */
@media (min-width:761px){[style*="flex-direction:column;gap:96px"]{gap:134px!important}.bleed.tp[style*="margin:64px 0"]{margin:90px 0!important}}
/* rule: slight parallax on every visual: js/parallax.js */
/* numbers (19 Dec): every stat number on a case page has one style, 56/56 (44-56 on tablets, 48 on phones);
   impact numbers count up via js/countup.js (the old CSS counter is switched off) */
.cu,.cu::after{animation:none!important}.cu::after{content:none!important}
.ctile>[style*="New York"],.kstat [style*="New York"],.sg [style*="New York"],.aaq{font-size:56px!important;line-height:56px!important}
.sg [style*="New York"]>span{font-size:inherit!important}
@media (min-width:761px) and (max-width:1279px){.ctile>[style*="New York"],.kstat [style*="New York"],.sg [style*="New York"],.aaq{font-size:clamp(44px,4.4vw,56px)!important;line-height:1!important}}
/* phones: 36/36 (19 Dec: a quarter smaller than 48, Hannes) */
@media (max-width:760px){.ctile>[style*="New York"],.kstat [style*="New York"],.sg [style*="New York"],.aaq{font-size:36px!important;line-height:36px!important}}

/* tablet: every section heading scales like Aliado's (clamp 46-64px) */
@media (min-width:761px) and (max-width:1439px){section:not(#contact) h2:not([style*="New York"]){font-size:clamp(46px,4.6vw,64px)!important}}

[style*="background:rgba(0,0,0,.1)"]{background-color:#DDDDDA!important}
@media (hover:hover){.bleed:hover .ft-i,.bleed.ph .ft-i,.fx:focus .ft-i{transform:none}.bleed:not(.sol) .ft-i{transform:none!important}.bleed.sol .ft-i{transform:rotateY(180deg)!important}.fx{cursor:default}.fx.solz{cursor:pointer}}
@media (hover:none){.bleed:hover .ft-i,.fx:focus .ft-i,.bleed.ph .ft-i{transform:none}.fx.on .ft-i{transform:rotateY(180deg)!important}}
@media (max-width:760px){[style*="right:32px;bottom:32px;display:flex;gap:12px"]{right:16px!important;bottom:16px!important}}
.fx .ft{margin:0 -1px -1px 0}
.bleed.ph .ft-i{transform:rotateY(180deg)}
@media (max-width:760px){
 /* the generic phone swaps below never reach inside a scaled-down visual (stage, goals, hero, solution phones): those keep their desktop layout and only shrink as a whole (19 Dec) */
 [style*="padding:0 40px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){padding-left:16px!important;padding-right:16px!important}
 [style*="padding:80px 40px 0"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){padding:48px 16px 0!important}
 [style*="padding:160px 40px 160px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){padding:72px 16px!important}
 [style*="padding:160px 40px 56px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){padding:72px 16px 40px!important}
 [style*="margin:0 -40px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *),[style*="margin:80px -40px 0"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){margin-left:-16px!important;margin-right:-16px!important}
 [style*="margin:80px -40px 0"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){margin-top:40px!important}
 [style*="margin:72px 0 0 calc"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){margin-top:40px!important}
 [style*="padding:48px 40px 48px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){padding:32px 16px!important}
 [style*="padding:40px 40px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){padding:24px 16px 28px!important}
 [style*="padding:28px 40px 32px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *),[style*="padding:32px 40px 32px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *),[style*="padding:40px 40px 44px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){padding:24px 16px!important}
 [style*="grid-template-columns"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){grid-template-columns:1fr!important}
 [style*="grid-template-columns:1fr 1fr"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){grid-template-columns:1fr 1fr!important}
 [style*="grid-template-columns:repeat(4"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){grid-template-columns:1fr 1fr!important}
 [style*="grid-column:"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){grid-column:auto!important}[style*="grid-row:"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){grid-row:auto!important}
 .bleed[style*="height:540px"]{grid-template-columns:1fr!important;height:auto!important}
 .bleed[style*="height:540px"]>div[style*="isolation:isolate"]{height:260px;order:-1}
 .bleed[style*="height:540px"] [style*="grid-template-rows:minmax"]{grid-template-rows:auto!important}
 div[style*="grid-template-columns:repeat(3:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *),minmax(0,1fr))"]:not([aria-hidden])>div{text-align:center;align-items:center!important}
 [style*="height:640px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){height:260px!important}
 [style*="height:min(56vw:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *),880px)"]{height:300px!important;min-height:0!important}
 img[style*="height:96px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){height:56px!important}
 [style*="font-size:76px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){font-size:40px!important;line-height:44px!important;letter-spacing:-1.2px!important}
 [style*="font-size:72px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){font-size:56px!important;line-height:56px!important}
 [style*="font-size:64px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){font-size:48px!important;line-height:48px!important}
 [style*="font-size:44px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){font-size:28px!important;line-height:34px!important;letter-spacing:-.7px!important}
 [style*="font-size:24px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){font-size:20px!important;line-height:28px!important}
 ul[style*="grid-template-columns:repeat(3"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){display:none!important}
 [style*="flex-direction:column;gap:96px"]:not(:where(.kv,.kgoal,.khero,.kblue,.aav) *){gap:78px!important}
 .fx{height:400px}
 .fx [style*="padding:40px 40px 36px"]>[style*="margin-top:auto"],.fx [style*="padding:40px 40px 36px"]>[style*="margin:auto 0 0"]{margin-top:20px!important}
 header>div{margin:0 16px!important;padding:0 16px!important}
 .bleed::before,.bleed::after{background:var(--line)!important}
 header a.obtn[href="../"]{margin-left:-16px!important;padding:0 20px 0 16px!important}
 .fx>div[style*="grid-template-columns:repeat(3"]{grid-template-columns:repeat(3,minmax(0,1fr))!important}
 .fx [style*="padding:40px 40px"],.fx [style*="padding:40px 32px"]{padding:24px 16px!important}
}
@media (max-width:760px){
 /* type audit scale */
 h2[style*="clamp(40px,4.6vw,64px)"]{font-size:32px!important;line-height:36px!important;letter-spacing:-.8px!important}
 /* every section heading (not only Aliado's markup) gets the same phone size, so it stands apart from the 24px step headings (19 Dec) */
 section:not(#contact) h2:not([style*="New York"]){font-size:32px!important;line-height:36px!important;letter-spacing:-.8px!important}
 /* step caption -> step heading: 8px on phones (19 Dec, Hannes) */
 span+h3{margin-top:8px!important}
 [style*="font-size:44px"]{font-size:24px!important;line-height:30px!important;letter-spacing:-.4px!important}
 [style*="font-size:72px"],[style*="font-size:64px"]{font-size:28px!important;line-height:34px!important}
 #contact h2{font-size:32px!important;line-height:36px!important;letter-spacing:-.3px!important}
 [style*="padding:40px 40px 44px"] [style*="font-size:17px"],[style*="padding:28px 40px 32px"] [style*="font-size:17px"],[style*="padding:32px 40px 32px"] [style*="font-size:17px"]{font-size:15px!important;line-height:22px!important}
 h1:not([style*="New York"]),h2:not([style*="New York"]),h3:not([style*="New York"]),.nxt span{font-weight:600!important}
 header>div{margin:0 16px!important}
 [style*="padding-left:40px;font-family"]{padding-left:16px!important;margin-left:0!important}
 [style*="max-width:1184px;margin:0 auto"]{margin-left:16px!important;margin-right:16px!important}
 .nxt{padding:32px 16px!important}
 /* steps: icon/number on top, text right below; icons 14px on phones (19 Dec) */
 [style*="padding:28px 40px 32px"]{justify-content:flex-start!important;gap:12px!important;padding:24px 16px 28px!important}
 [style*="padding:28px 40px 32px"]>span[style*="width:52px"]{width:28px!important;height:28px!important;justify-content:flex-start!important}
 [style*="padding:28px 40px 32px"] svg{width:28px!important;height:28px!important}
 [style*="padding:28px 40px 32px"] [style*="font-size:72px"]{display:block}
 [style*="padding:28px 40px 32px"] [style*="font-size:17px"]{margin-top:0!important}
 /* fact and stat tiles: a row of two stays side by side (19 Dec, Hannes) */
 div:has(>.ctile:nth-child(2):last-child){grid-template-columns:1fr 1fr!important}
 /* features: text first, then the clip, so its ↑ caption sits right under it */
 .bleed>.fx{order:-1}
 [style*="color:#C9CAC3;text-wrap:pretty"]{font-size:15px!important;line-height:22px!important}
 .vbar,.vfull{margin-top:24px!important}
 .vbar a{grid-template-columns:1fr!important}
 .vbar .vb-txt{padding:24px 16px!important}.vbar .vb-cta{padding-top:16px!important}.vbar .vb-play{width:56px!important;height:56px!important;margin:-28px 0 0 -28px!important}.vbar .vb-th{height:auto!important;aspect-ratio:16/9}
 /* impact principles: compact, four rows per screen */
 [style*="padding:32px 40px 32px;min-height:150px"]{padding:20px 16px 24px!important;min-height:0!important}
 [style*="padding:32px 40px 32px;min-height:150px"]>svg{width:40px!important;height:40px!important}
 [style*="padding:32px 40px 32px;min-height:150px"]>span{margin-top:12px!important}
 [style*="padding:32px 40px 32px;min-height:150px"]>p{margin-top:4px!important}
 /* obvious problem figures: text left-aligned */
 .sg>div{text-align:left!important}
 header a.obtn[href="../"]{margin-left:-16px!important}
 [style*="margin:24px auto 0;max-width:560px"]{font-size:15px!important;line-height:22px!important}
 .nxt>span[aria-hidden]{height:30px!important}
 .nxt svg{width:30px!important;height:30px!important}
}'''
html=page(title,helmet,body,mount,'../',CASE_M,abar('All work','../#work'))
open(OUT+'aliado/index.html','w').write(html); print('aliado',len(html))

# ---------------- Knowunity case (preview only for now: not copied to the GitHub repo)
KN_M=open(GEN+'kn_case.css').read() if os.path.exists(GEN+'kn_case.css') else ''
KN_JS=open(GEN+'kn_case.js').read() if os.path.exists(GEN+'kn_case.js') else ''
title,helmet,body,js=split(PF+'KnowunityCase.dc.html')
kmount=js[js.index('componentDidMount() {')+len('componentDidMount() {'):js.index('renderVals()')].rstrip().rstrip('}')
body=body.replace('href="MainV12.dc.html"','href="../"').replace('href="AliadoCaseV12.dc.html"','href="../aliado/"')
os.makedirs(OUT+'knowunity',exist_ok=True)
html=page(title,helmet,body,kmount,'../',CASE_M+KN_M,abar('All work','../#work'),KN_JS)
open(OUT+'knowunity/index.html','w').write(html); print('knowunity',len(html))

# ---------------- Rewind case (2 Jan 2027): board RW9 inside Aliado's header, "Next up" and footer (see make_rw.py); no parallax (data-nopx)
import sys as _sys0; _sys0.path.insert(0, GEN); import make_rw
title,helmet,body=make_rw.assemble(ROOT)
os.makedirs(OUT+'rewind',exist_ok=True)
html=page(title,helmet,body,mount,'../',CASE_M,abar('All work','../#work'))
open(OUT+'rewind/index.html','w').write(html); print('rewind',len(html))

# ---------------- Landing
title,helmet,body,js=split(PF+'MainV12.dc.html')
body=body.replace('href="AliadoCaseV12.dc.html"','href="aliado/"').replace('<header style="--fg:{{ hFg }};','<header style="--hbg:{{ hBg }};--fg:{{ hFg }};',1)
js=js.replace("'AliadoCaseV12.dc.html'","'aliado/'").replace("/\\.dc\\.html$/.test(c[6])","!/^https?:/.test(c[6])")
assert "!/^https?:/.test(c[6])" in js
# Aleph Alpha (18 Dec): the card opens the password-protected case
if os.path.exists(OUT + 'aleph-alpha/index.html'):
    assert body.count('<a href="#work-aa" class="cta-rise"') == 1
    body = body.replace('<a href="#work-aa" class="cta-rise"', '<a href="aleph-alpha/" class="cta-rise"', 1)
    _ea = "ea: ['#F6F6F3', '#121212', 'rgba(0,0,0,.1)', '#121212', '#F6F6F3', '#33342F', '']"
    assert js.count(_ea) == 1
    js = js.replace(_ea, _ea[:-3] + "'aleph-alpha/']")
LAND_M=open(GEN+'landing_mobile.css').read() if os.path.exists(GEN+'landing_mobile.css') else ''
html=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="Hannes Maurer, product designer: I discover the problem behind the problem and build 0→1 products that solve it.">
{fix_blobs(helmet,'')}
<style>sc-for,sc-if{{display:contents}}#dc-root{{visibility:hidden}}#dc-root.on{{visibility:visible}}{LAND_M}{ABAR_CSS}html{{background:linear-gradient(#F6F6F3 50%,#121212 50%)}}</style>
</head><body>
<script src="js/pt.js"></script>
<div id="dc-root">{fix_blobs(body,'')}</div>
{abar('See the work','#work')}
<script>window.ABAR_BG=['#contact','#dc-root .low'];window.ABAR_ZONES=[['#work','See the work','#work'],['#work-al','Explore Aliado','aliado/'],['#approach','Get in touch','#contact'],['#voices','Get in touch','#contact'],['#about','Get in touch','#contact'],['#contact','Write me an email','mailto:hannes@designspace.studio']];</script>\n<script src="js/dc-lite.js"></script>
<script src="js/hs.js"></script>
<script src="js/tilefix.js"></script>
<script src="js/hdr.js"></script>
<script>
{js}
(function(){{var r=document.getElementById('dc-root');dcMount(r,Component);r.classList.add('on');}})();
{ABAR_JS}
</script>
</body></html>'''
open(OUT+'index.html','w').write(html); print('index',len(html))

# ---------------- preview-only home: Knowunity card opens knowunity/ (GitHub keeps index.html)
prev=html.replace('<a href="#work-kn" class="cta-rise"','<a href="knowunity/" class="cta-rise"',1)
prev=prev.replace("ek: ['#F6F6F3', '#121212', 'rgba(0,0,0,.1)', '#121212', '#F6F6F3', '#33342F', '']","ek: ['#F6F6F3', '#121212', 'rgba(0,0,0,.1)', '#121212', '#F6F6F3', '#33342F', 'knowunity/']",1)
assert prev.count('href="knowunity/"')==1 and "'knowunity/']" in prev
# Knowunity is live since 17 Dec: the public home links to it too
open(OUT+'index.html','w').write(prev)

# ---------------- seams: solid colour instead of 10% black (overlaps no longer darken), all pages
import re as _re
SEAM = '#E5E5E2'  # about 7% black on #F6F6F3 (17 Dec: subtler than 10%)
def _solid(t):
    keep = "out.hgHintC = lum < 0.3 ? 'rgba(0,0,0,.38)' : 'rgba(0,0,0,.1)'"
    t = t.replace(keep, '@@KEEP@@')
    t = t.replace('rgba(0,0,0,.1)', SEAM).replace('#DDDDDA', SEAM)
    return t.replace('@@KEEP@@', keep)
for _f in ('index.html', 'aliado/index.html', 'knowunity/index.html', 'rewind/index.html'):
    _p = OUT + _f; _t = open(_p).read(); open(_p, 'w').write(_solid(_t))
print('seams solid')

# ---------------- fact & stat tiles (18 Dec): icon or number sits right above its text, at the bottom of the tile;
# texts in one row get the same height (js/tiles.js) so icons and numbers line up
TILE_OLD = 'padding:28px 40px 32px;display:flex;flex-direction:column;justify-content:space-between;gap:24px'
TILE_NEW = 'padding:28px 40px 32px;display:flex;flex-direction:column;justify-content:flex-end;gap:16px'
for _f in ('aliado/index.html', 'knowunity/index.html'):
    _p = OUT + _f; _t = open(_p).read()
    _n = _t.count('<div style="background:#F6F6F3;' + TILE_OLD + '"')
    _t = _t.replace('<div style="background:#F6F6F3;' + TILE_OLD + '"', '<div class="ctile" style="background:#F6F6F3;' + TILE_NEW + '"')
    # stat tiles built without the fact-tile style (Aliado's 5 / 16 / 3) are tiles too (19 Dec)
    _t = _t.replace('<div style="background:#F6F6F3;padding:28px 40px 32px;display:flex;flex-direction:column;align-items:flex-start;justify-content:flex-end', '<div class="ctile" style="background:#F6F6F3;padding:28px 40px 32px;display:flex;flex-direction:column;align-items:flex-start;justify-content:flex-end')
    _t = _t.replace('</body>', '<script src="../js/tiles.js"></script>\n</body>', 1)
    open(_p, 'w').write(_t); print('tiles', _f, _n)

# ---------------- "problem behind" moment (18 Dec): like Aliado, the process section turns dark while the
# problem-behind block crosses the middle of the screen (Aliado's #proc/.tp script does the toggling)
DARK_CSS = ('#proc{transition:background-color .7s ease}#proc.dk{background:#121212}'
            '#proc>div{transition:border-color .7s ease}#proc.dk>div{border-color:#33342F!important}'
            '#proc h2,#proc>div>div:first-child>span,#proc>div>div:first-child>p{transition:color .7s ease}'
            '#proc.dk h2{color:#F6F6F3}#proc.dk h2 em{color:#9DB0FF!important}'
            '#proc.dk>div>div:first-child>span,#proc.dk>div>div:first-child>p{color:#A9AAA3!important}'
            '.pstep{transition:opacity .7s ease}#proc.dk .pstep:not(.tp){opacity:.35}')
def problem_dark(h, marker):
    i = h.find('>The process<'); assert i > 0
    st = h.rfind('<section', 0, i)
    assert h[st:st + 9] == '<section ' and 'id="proc"' not in h[st:st + 200]
    h = h[:st] + '<section id="proc" ' + h[st + 9:]
    c = h.find('<div style="margin-top:80px;display:flex;flex-direction:column;gap:96px">', st)
    assert c > 0
    pos = h.index('>', c) + 1; out = []; n_tp = 0
    while True:
        m = re.compile(r'<div\b|</div>').search(h, pos)
        if m.group(0) == '</div>': break  # end of the steps container
        cs = m.start(); depth = 0
        for k in re.finditer(r'<div\b|</div>', h[cs:]):
            depth += 1 if k.group(0) != '</div>' else -1
            if depth == 0: ce = cs + k.end(); break
        out.append((cs, ce)); pos = ce
    for cs, ce in reversed(out):
        tp = marker in h[cs:ce]; n_tp += tp
        cls = 'pstep' + (' tp' if tp else '')
        tag_end = h.index('>', cs); mc = re.match(r'<div class="([^"]*)"', h[cs:tag_end])
        if mc:  # keep the step's own class (e.g. Knowunity's .kg, which stacks it on phones): one class attribute only
            h = h[:cs] + '<div class="' + cls + ' ' + mc.group(1) + '"' + h[cs + mc.end():]
        else:
            h = h[:cs] + '<div class="' + cls + '" ' + h[cs + 5:]
    assert n_tp == 1, (marker, n_tp)
    return h
for _f, _mk in (('knowunity/index.html', '04 · The problem behind it'),):
    _p = OUT + _f; _t = problem_dark(open(_p).read(), _mk); open(_p, 'w').write(_t); print('problem dark', _f)

# ---------------- "Next up" (31 Dec, canvas boards E8a/E8b/E8d): a full-width row between the rails, title and arrow on the
# left, the next project's picture on the right (on top on phones), then a 160px gap (72 on phones) before the footer.
# The row replaces the old text-only .nxt; its target follows the old link: Knowunity -> Aleph Alpha (1 Jan), Aleph Alpha -> Knowunity, Aliado -> Rewind.
NEXT_UP = {
    '../knowunity/': ('../knowunity/', 'Knowunity', 'Turned a plain AI chat into a learning companion used by 10M+ students',
                      'debaa7b02eccecda59a8787529d2d600.webp', '#DCE4FE', False),  # the home card's visual, rendered (1 Jan)
    '../aliado/': ('../aliado/', 'Aliado', 'Designed an AI system with surgeons to support cancer treatment decisions',
                   '5764e983a9a646b44b9b806ce8a543e2.jpg', '', False),
    '../aleph-alpha/': ('../aleph-alpha/', 'Aleph Alpha', 'Built a tool 0→1 for AI engineers to prototype, evaluate and monitor their workflows',
                        'b83d9400a0cbde3e754ab23d8d2add65.webp', '#0E0E10', True),
    '../': ('../rewind/', 'Rewind', 'How building one app a week taught me to leverage AI for my work',  # Aliado -> Rewind (2 Jan: the case page replaces home's #now)
            'ca895a1ec88c6787625a0a94fb574942.webp', '#050505', False),
}
NU_CSS = """
.nu{position:relative}
/* the row sits outside the Aleph Alpha page's font wrapper, so it sets the page font itself (1 Jan) */
.nu{font-family:-apple-system,BlinkMacSystemFont,'SF Pro Text',Inter,system-ui,sans-serif}
.nu-a{display:grid;grid-template-columns:minmax(0,1fr) 520px;min-height:368px;margin:0 -40px;color:#121212;text-decoration:none}
.nu-a:focus-visible{outline:3px solid #2B4BFF;outline-offset:-3px}
.nu-v{position:relative;overflow:hidden;height:368px;order:2}.nu-v>img{display:block;width:100%;height:100%;object-fit:cover;transition:transform .5s cubic-bezier(.2,.7,.2,1)}.nu-v>img.ct{object-fit:contain}
.nu-v.dots{background-image:radial-gradient(rgba(255,255,255,.13) 1px,transparent 1.2px);background-size:16px 16px}.nu-v.dots>img{padding:32px;box-sizing:border-box}
/* the row's own bottom line between the rails (the fading .flb line only runs outside them) */
.nu-a{border-top:1px solid #E5E5E2;border-bottom:1px solid #E5E5E2}
/* "Explore more projects": the section heading style (as "The solution"), above the row (1 Jan) */
.nu-hd{padding:160px 0 80px;text-align:center}
.nu-a:hover .nu-v>img{transform:scale(1.02)}
.nu-tx{padding:40px;display:flex;flex-direction:column;justify-content:space-between;align-items:flex-start;gap:16px}
.nu-lb{display:block;font-size:12px;line-height:16px;font-weight:500;letter-spacing:1px;text-transform:uppercase;color:#55574F}
.nu-h{margin:16px 0 0;max-width:551px;font-weight:500;font-size:44px;line-height:50px;letter-spacing:-1.2px;text-wrap:pretty}
.nu-ar{flex:none;margin-left:-5px;transition:transform .3s cubic-bezier(.2,.7,.2,1)}.nu-a:hover .nu-ar{transform:translateX(8px)}
.nu-gap{height:160px}
.nu+.nu-gap+#contact{border-top:1px solid #E5E5E2}
@media (prefers-reduced-motion:reduce){.nu-v>img,.nu-ar{transition:none}.nu-a:hover .nu-v>img,.nu-a:hover .nu-ar{transform:none}}
/* the column carries the page's inline column style, so the shared tablet/phone rules ([style*="max-width:1184px"]) place its rails */
@media (max-width:760px){.nu-hd{padding:72px 0 40px}.nu-a{grid-template-columns:minmax(0,1fr);margin:0 -16px}.nu-v{height:auto;aspect-ratio:520/368;order:0}
 .nu-tx{padding:32px 16px}.nu-h{font-size:24px;line-height:30px;font-weight:600;letter-spacing:-.4px;margin-top:12px}.nu-ar{width:28px;height:28px;margin-left:-3px}.nu-gap{height:72px}}
"""
def next_up(h):
    m = re.search(r'<section class="bleed-t" style="position:relative;--line:#E5E5E2"><div style="[^"]*"><a href="([^"]*)" class="nxt".*?</section>', h, re.S)
    assert m, 'no next-up section'
    href, name, title, img, bg, contain = NEXT_UP[m.group(1)]
    row = ('<section class="bleed-t nu" style="--line:#E5E5E2"><div class="nu-c" style="max-width:1184px;margin:0 auto;padding:0 40px;border-left:1px solid #E5E5E2;border-right:1px solid #E5E5E2">'
           '<div class="nu-hd"><h2 style="margin:0 auto;font-family:-apple-system,BlinkMacSystemFont,\'SF Pro Display\',Inter,system-ui,sans-serif;font-weight:500;font-size:clamp(40px,4.6vw,64px);line-height:1.06;letter-spacing:-1.8px;text-wrap:pretty;max-width:900px">Explore more projects</h2></div><a class="nu-a fl" href="' + href + '">'
           '<div class="nu-v' + (' dots' if bg == '#0E0E10' else '') + '" data-crop' + (' style="background-color:' + bg + '"' if bg else '') + '><img' + (' class="ct"' if contain else '') +
           ' src="../assets/' + img + '" alt=""></div>'
           '<div class="nu-tx"><div><span class="nu-lb">' + name + '</span><h3 class="nu-h">' + title + '</h3></div>'
           '<svg class="nu-ar" width="40" height="40" viewBox="0 0 40 40" fill="none" aria-hidden="true"><path d="M5 20h28M22 9l11 11-11 11" stroke="currentColor" stroke-width="3.6"/></svg>'
           '</div></a></div></section><div class="nu-gap" style="max-width:1184px;margin:0 auto;padding:0 40px;border-left:1px solid #E5E5E2;border-right:1px solid #E5E5E2"></div>')
    h = h[:m.start()] + row + h[m.end():]
    assert h.count('</head>') == 1
    return h.replace('</head>', '<style>' + NU_CSS + '</style>\n</head>', 1)
# ---------------- key moment + section dividers (19 Dec), all case pages
def case_post(h):
    # the key-moment script toggles 'kd' (dim the rest, js/keydark.js); the old dark '.dk' CSS stays unused
    n = h.count("classList.toggle('dk',"); assert n == 1, n
    h = h.replace("classList.toggle('dk',", "classList.toggle('kd',")
    # full-width blocks with a top line get fading lines past the rails
    def fl(m):
        tag = m.group(0)
        if 'class="' in tag: return tag.replace('class="', 'class="fl ', 1)
        return tag.replace('<div ', '<div class="fl" ', 1)
    h, k = re.subn(r'<div (?:class="[^"]*" )?(?:data-px )?style="margin:0 -40px;[^"]*border-top:1px solid #E5E5E2[^"]*"', fl, h)
    # a block that clips its content (overflow:hidden) cannot draw outside itself: its wrapper carries the lines
    h = h.replace('<div style="margin-top:80px"><div class="fl kgoal"', '<div class="fl" style="margin-top:80px"><div class="kgoal"')
    # section top lines fade out towards the screen edges like Aliado's (.bleed-t draws them) (19 Dec)
    h = re.sub(r'<section( id="proc")? style="border-top:1px solid #E5E5E2">', r'<section\1 class="bleed-t" style="position:relative;--line:#E5E5E2">', h)
    # a solution visual that sits above its step text gets its own bottom line (19 Dec)
    h = h.replace('<div style="position:relative"><div class="kblue"', '<div class="flb" style="position:relative"><div class="kblue"')
    # the dark "problem behind" step (Knowunity) gets the same fading lines as its neighbours (19 Dec)
    h = h.replace('class="pstep tp kg" style="margin:0 -40px;display:grid;grid-template-columns:1fr 1fr;gap:1px;background:#33342F;height:540px"', 'class="fl pstep tp kg" style="margin:0 -40px;display:grid;grid-template-columns:1fr 1fr;gap:1px;background:#33342F;height:540px;border-top:1px solid #E5E5E2;border-bottom:1px solid #E5E5E2"')
    print('fading dividers', k)
    return next_up(h)
for _f in ('aliado/index.html', 'knowunity/index.html', 'rewind/index.html'):
    _p = OUT + _f; _t = case_post(open(_p).read()); open(_p, 'w').write(_t)

# ---------------- Aleph Alpha case (18 Dec): built from a private source, published only encrypted (see make_aa.py)
import sys as _sys
_sys.path.insert(0, GEN)
import make_aa
_sd = make_aa.src_dir(ROOT)
if _sd:
    _t, _h, _b = make_aa.assemble(ROOT, _sd)
    _js = split(PF + 'AliadoCaseV12c.dc.html')[3]
    _amount = _js[_js.index('componentDidMount() {') + len('componentDidMount() {'):_js.index('renderVals()')].rstrip().rstrip('}')
    _html = page(_t, _h, _b, _amount, '../', CASE_M + open(GEN + 'aa_case.css').read(), abar('All work', '../#work'), open(GEN + 'aa_case.js').read())
    _html = _solid(_html)
    _html = problem_dark(_html, '04 · Turning point')
    _html = case_post(_html)
    _t2 = _html.count('<div style="background:#F6F6F3;' + TILE_OLD + '"')
    _html = _html.replace('<div style="background:#F6F6F3;' + TILE_OLD + '"', '<div class="ctile" style="background:#F6F6F3;' + TILE_NEW + '"')
    _html = _html.replace('<div style="background:#F6F6F3;' + TILE_NEW + '"', '<div class="ctile" style="background:#F6F6F3;' + TILE_NEW + '"')  # stat/fact tiles already written in the new style
    _html = _html.replace('<div style="background:#F6F6F3;padding:28px 40px 32px;display:flex;flex-direction:column;justify-content:flex-start;gap:24px"', '<div class="ctile" style="background:#F6F6F3;padding:28px 40px 32px;display:flex;flex-direction:column;justify-content:flex-start;gap:24px"')  # step 01's tiles
    _html = _html.replace('</body>', '<script src="../js/tiles.js"></script>\n</body>', 1)
    _pw = os.environ.get('AA_PASS') or open(os.path.join(_sd, 'password.txt')).read().strip()
    os.makedirs(OUT + 'aleph-alpha', exist_ok=True)
    open(OUT + 'aleph-alpha/index.html', 'w').write(make_aa.gate(make_aa.encrypt(_html, _pw)))
    if os.environ.get('AA_PLAIN'):  # local check only, never inside the repo
        open(os.environ['AA_PLAIN'], 'w').write(_html)
    print('aleph-alpha (encrypted)', len(_html))
else:
    print('aleph-alpha: no private source, kept the last encrypted page')

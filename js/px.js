/* OLD parallax, kept only for the encrypted Aleph Alpha page until it is rebuilt (it then loads js/parallax.js). Delete after that rebuild. */
/* Rule: every visual on a case page drifts slightly (±14px) as you scroll, like the Aliado photos (img.pxi).
   - children of a composed block marked [data-px] drift inside it
   - every other picture (img, video, svg) drifts on its own; a cropped photo (object-fit:cover) is scaled up just enough
     (30px) that the drift never shows an edge; a screenshot that fills its frame moves together with the frame
   Opt out with data-nopx on a section that has its own motion. Off for reduced motion. */
(function(){
  if(!document.getElementById('proc')||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
  var items=[],cand=[],seen=new Set();
  function add(el){if(seen.has(el))return;seen.add(el);items.push(el);el.style.willChange='translate';}
  function init(){
    document.querySelectorAll('[data-px]').forEach(function(b){if(b.closest('[data-nopx]'))return;[].forEach.call(b.children,add)});
    document.querySelectorAll('section img,section video,section svg').forEach(function(e){
      if(e.classList.contains('pxi')||e.closest('header,footer,.nxt,[data-px],[data-nopx],#aaCmp')||(e.tagName.toLowerCase()==='svg'&&e.parentElement.closest('svg')))return;
      cand.push(e)});
    f();
  }
  function classify(vh){cand=cand.filter(function(e){
    var r=e.getBoundingClientRect();if(r.bottom<-200||r.top>vh+200||!r.width)return true;
    for(var a=e.parentElement;a;a=a.parentElement)if(seen.has(a))return false;
    if(r.width*r.height<40000)return false;
    var pr=e.parentElement.getBoundingClientRect();
    if(Math.abs(r.width-pr.width)<4&&Math.abs(r.height-pr.height)<4){
      /* a cropped photo is scaled just enough to hide the drift; a framed screenshot moves with its frame, never cropped */
      if(getComputedStyle(e).objectFit==='cover'){e.style.scale=(1+30/r.height).toFixed(3);add(e)}else add(e.parentElement);
    }else add(e);return false})}
  function f(){var vh=innerHeight||900;classify(vh);items.forEach(function(el){var r=el.getBoundingClientRect();
    var cur=parseFloat((el.style.translate||'0 0').split(' ')[1])||0,top=r.top-cur;
    if(r.bottom<-100||top>vh+100)return;
    var y=Math.max(-14,Math.min(14,-((top+r.height/2)-vh/2)*0.04));el.style.translate='0 '+y.toFixed(1)+'px'})}
  var q=0;addEventListener('scroll',function(){if(!q)q=requestAnimationFrame(function(){q=0;f()})},{passive:true});
  addEventListener('resize',f);
  if(document.readyState==='complete')init();else addEventListener('load',init);
})();

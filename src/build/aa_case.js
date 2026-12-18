
/* Aleph Alpha case: fit the scaled product mocks to the available width, and drive the before/after slider. */
(function(){
  function fit(){
    var small=innerWidth<1280;
    [].forEach.call(document.querySelectorAll('[data-sc]'),function(el){
      var d=el.getAttribute('data-sc').split('x'),W=+d[0],H=+d[1];
      var cmp=el.closest('#aaCmp');
      var box=cmp||el.parentElement;
      var s=box.clientWidth/W;
      el.style.transform='scale('+s+')';
      if(cmp){cmp.style.height=Math.round(H*s)+'px';var bw=cmp.querySelector('[style*="width:1040px;background:#17171C"]');if(bw)bw.style.width=cmp.clientWidth+'px';}
      else box.style.height=Math.round(H*s)+'px';
      var blk=(cmp||box).closest('[style*="height:680px"],[style*="height:720px"]');
      if(blk){if(!blk.dataset.h)blk.dataset.h=blk.style.height;var h=(cmp?cmp:box).getBoundingClientRect().height;blk.style.height=small?Math.round(h+(innerWidth<761?64:120))+'px':blk.dataset.h;}
    });
  }
  /* sketch panels on phones: shrink compositions wider than the panel */
  function sk(){[].forEach.call(document.querySelectorAll('[style*="background-color:#EFEEE9"],[style*="background-color:#2A2B27"]'),function(p){
    [].forEach.call(p.children,function(c){c.style.zoom='';if(getComputedStyle(c).position==='absolute')return;var w=Math.max(c.scrollWidth,c.getBoundingClientRect().width),pw=p.clientWidth;
      if(w>pw*0.96){c.style.zoom=(pw*0.9/w).toFixed(3);}});});}
  addEventListener('resize',sk);addEventListener('load',sk);setTimeout(sk,300);
  /* plain screenshot frames (no data-sc) centred in a tall dark block: shrink the block with the image */
  function frames(){var small=innerWidth<1280;[].forEach.call(document.querySelectorAll('[style*="height:680px"],[style*="height:720px"]'),function(blk){
    if(blk.querySelector('[data-sc]')||blk.querySelector('#aaCmp'))return;var f=blk.querySelector('[style*="translate(-50%,-50%)"]');if(!f)return;
    if(!blk.dataset.h)blk.dataset.h=blk.style.height;var h=f.getBoundingClientRect().height;if(h<40)return;blk.style.height=small?Math.round(h+(innerWidth<761?64:120))+'px':blk.dataset.h;});}
  addEventListener('resize',frames);addEventListener('load',frames);setTimeout(frames,300);
  /* mock windows that shrink by width (not by transform) scale their corner radius too, like a screenshot would */
  var rws=null;
  function rr(){
    if(!rws){rws=[];document.querySelectorAll('section [style*="border-radius"]').forEach(function(e){
      var m=/(?:^|;)\s*width:\s*(\d+)px/.exec(e.getAttribute('style')||''),own=m?+m[1]:0,ref=e;
      if(!own&&/inset:\s*0/.test(e.getAttribute('style')||'')){var pm=/(?:^|;)\s*width:\s*(\d+)px/.exec(e.parentElement.getAttribute('style')||'');if(pm){own=+pm[1];ref=e.parentElement}}
      var r=parseFloat(getComputedStyle(e).borderTopLeftRadius)||parseFloat(getComputedStyle(e).borderTopRightRadius);
      if(own>=600&&r>=6&&e.style.borderRadius&&!/[%/]/.test(e.style.borderRadius))rws.push({e:e,ref:ref,w:own,r:e.style.borderRadius});});}
    rws.forEach(function(o){var k=Math.min(1,o.ref.offsetWidth/o.w);
      o.e.style.borderRadius=k<0.98?o.r.split(/\s+/).map(function(v){return (parseFloat(v)*k).toFixed(1)+'px'}).join(' '):o.r;});
  }
  addEventListener('resize',rr);addEventListener('load',rr);setTimeout(rr,350);
  addEventListener('resize',fit);addEventListener('load',fit);if(document.fonts)document.fonts.ready.then(fit);fit();setTimeout(fit,300);

  var cmp=document.getElementById('aaCmp');if(!cmp)return;
  var inp=cmp.parentElement.querySelector('.cmp-in')||document.querySelector('.cmp-in');
  var clip=cmp.querySelector('[style*="border-right:3px solid"]');
  var knob=document.querySelector('.cmp-knob');
  var tags=[].filter.call(cmp.querySelectorAll('span'),function(x){return x.parentElement===cmp&&/^(Before|After)$/.test(x.textContent.trim())});
  function set(p){if(clip)clip.style.width=p+'%';if(knob)knob.style.left=p+'%';if(inp)inp.value=p;}
  var done=false,raf=0;
  function stop(){done=true;cancelAnimationFrame(raf);}
  /* the whole window is the handle on desktop (phones keep the strip under it, so the page still scrolls) */
  function reach(){if(!inp)return;var big=innerWidth>760;inp.style.top=big?'0':'100%';inp.style.height=big?'calc(100% + 44px)':'44px';inp.style.touchAction='pan-y';}
  reach();addEventListener('resize',reach);
  /* hint chip next to the knob until the first drag */
  var hint=null;
  if(knob){hint=document.createElement('span');hint.textContent='Drag to see the before';
    hint.setAttribute('style','position:absolute;left:calc(100% + 10px);top:9px;background:#121212;color:#fff;border-radius:10px;padding:2px 8px;font-size:12px;line-height:16px;font-weight:600;white-space:nowrap;box-shadow:0 0 0 1px rgba(255,255,255,.25);opacity:0;transition:opacity .3s ease');
    knob.appendChild(hint);}
  function showTags(v){tags.forEach(function(t){t.style.opacity=v?1:0});}
  var used=false;
  if(inp){inp.addEventListener('input',function(){stop();set(+inp.value);showTags(1);if(!used){used=true;if(hint)hint.style.opacity=0;}});
    ['pointerup','pointercancel','blur'].forEach(function(e){inp.addEventListener(e,function(){showTags(0)})});
    cmp.addEventListener('pointerenter',function(){showTags(1)});cmp.addEventListener('pointerleave',function(){showTags(0)});}
  function intro(){if(hint&&!used)hint.style.opacity=1;}
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(reduce||typeof IntersectionObserver==='undefined'){set(50);intro();return;}
  set(96);
  var io=new IntersectionObserver(function(en){if(!en.some(function(e){return e.isIntersecting})||done)return;io.disconnect();
    var t0=performance.now();function step(t){if(done)return;var k=Math.min(1,(t-t0)/1200),e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;set(96-46*e);if(k<1)raf=requestAnimationFrame(step);else{done=true;intro();}}raf=requestAnimationFrame(step);},{threshold:.4});
  io.observe(cmp);
})();

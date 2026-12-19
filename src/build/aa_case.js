
/* Aleph Alpha case: fit the scaled product mocks to the available width, and drive the before/after slider. */
(function(){
  function fit(){
    var small=innerWidth<1280;
    [].forEach.call(document.querySelectorAll('[data-sc]'),function(el){
      var d=el.getAttribute('data-sc').split('x'),W=+d[0],H=+d[1];
      var box=el.parentElement;
      var s=box.clientWidth/W;
      el.style.transform='scale('+s+')';
      box.style.height=Math.round(H*s)+'px';
      var blk=box.closest('[style*="height:680px"],[style*="height:720px"]');
      if(blk){if(!blk.dataset.h)blk.dataset.h=blk.style.height;var h=box.getBoundingClientRect().height;blk.style.height=small?Math.round(h+(innerWidth<761?64:120))+'px':blk.dataset.h;}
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

  /* before/after slider (19 Dec): one component. The whole window is the handle (mouse and touch). Touch keeps vertical
     scrolling (CSS touch-action:pan-y); a drag starts after 4px of horizontal movement, so a tap still reaches the Heatmap toggle. */
  (function(){
    var c=document.getElementById('aaCmp');if(!c)return;
    var inp=c.querySelector('.aacmp-in'),W=1640;
    var p=50,used=false,drag=null,raf=0,io=null,skipClick=false,hideT=0;
    function set(v){p=Math.max(0,Math.min(100,v));c.style.setProperty('--p',p+'%');inp.value=p;c.classList.toggle('nb',p<=30);c.classList.toggle('na',p>=70);}
    function size(){var w=c.clientWidth;if(!w)return;c.style.setProperty('--s',(w/W).toFixed(5));c.style.setProperty('--k',Math.min(1,w/1040).toFixed(3));}
    size();addEventListener('resize',size);if(window.ResizeObserver)new ResizeObserver(size).observe(c);
    function stopIntro(){cancelAnimationFrame(raf);if(io){io.disconnect();io=null;}intro.done=true;}
    var intro={done:false};
    function firstUse(){if(used)return;used=true;c.classList.remove('hint');}
    function chips(){}
    function at(e){var r=c.getBoundingClientRect();return (e.clientX-r.left)/r.width*100;}
    c.addEventListener('pointerdown',function(e){
      if(e.pointerType==='mouse'&&e.button!==0)return;
      drag={id:e.pointerId,x:e.clientX,y:e.clientY,on:false};
    });
    c.addEventListener('pointermove',function(e){
      if(!drag||e.pointerId!==drag.id)return;
      if(!drag.on){
        var dx=Math.abs(e.clientX-drag.x),dy=Math.abs(e.clientY-drag.y);
        if(dx<4||(e.pointerType!=='mouse'&&dx<dy))return;
        drag.on=true;stopIntro();firstUse();chips(true);
        try{c.setPointerCapture(e.pointerId);}catch(_){}
      }
      set(at(e));
    });
    function end(e){
      if(!drag||e.pointerId!==drag.id)return;
      var was=drag.on;drag=null;
      if(was){skipClick=true;setTimeout(function(){skipClick=false;},60);if(e.pointerType!=='mouse'||!c.matches(':hover'))chips(false);}
    }
    c.addEventListener('pointerup',end);c.addEventListener('pointercancel',end);
    c.addEventListener('click',function(e){if(skipClick){e.stopPropagation();e.preventDefault();}},true);
    c.addEventListener('dragstart',function(e){e.preventDefault();});
    c.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse')chips(true);});
    c.addEventListener('pointerleave',function(e){if(e.pointerType==='mouse'&&!drag)chips(false);});
    /* keyboard (the range input is the accessible handle) */
    inp.addEventListener('input',function(){stopIntro();firstUse();set(+inp.value);chips(true);clearTimeout(hideT);hideT=setTimeout(function(){if(!c.matches(':hover'))chips(false);},900);});
    /* intro: starts at the before, slides to the middle once the window is mostly in view */
    function ready(){if(!used)c.classList.add('hint');}
    var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(reduce||typeof IntersectionObserver==='undefined'){set(50);ready();return;}
    set(96);
    io=new IntersectionObserver(function(en){
      if(!en.some(function(e){return e.isIntersecting})||intro.done)return;
      io.disconnect();io=null;
      var t0=performance.now();
      raf=requestAnimationFrame(function s(t){if(intro.done)return;var k=Math.min(1,(t-t0)/1200),e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;set(96-46*e);
        if(k<1)raf=requestAnimationFrame(s);else{intro.done=true;ready();}});
    },{threshold:.4});
    io.observe(c);
  })();
})();

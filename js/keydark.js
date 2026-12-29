/* Key moment (19 Dec rule): around the "problem behind" step (.tp) the page goes dark.
   - The page background and the top bar fade to dark (CSS custom property --kd, 0 = bright, 1 = dark, set here through a
     script-owned stylesheet, never el.style). It starts when 20% of the step is in view and finishes once only the last
     20% of it is left at the top of the screen (the way back is the same in reverse).
   - Everything else on the page dims with it (class .kdx, CSS in the build's CASE_M): every sibling of the step and of
     each of its ancestors, up to the page root. The step stays as it is; so do the top bar and the fixed bars. */
(function(){
  var R=document.documentElement, tp=document.querySelector('.tp');
  if(!tp)return;
  var SKIP={SCRIPT:1,STYLE:1,HEADER:1,LINK:1,TEMPLATE:1};
  for(var el=tp;el&&el.parentElement&&el!==document.body;el=el.parentElement){
    var sib=el.parentElement.children;
    for(var i=0;i<sib.length;i++){
      var s=sib[i];
      if(s===el||SKIP[s.tagName]||s.id==='abar'||s.id==='mnav'||s.id==='toTop')continue;
      var pos=getComputedStyle(s).position;if(pos==='fixed'||pos==='sticky')continue;
      if(s.querySelector&&s.querySelector('header'))continue; /* never dim a wrapper that holds the top bar */
      s.classList.add('kdx');
    }
  }
  /* centred section headings (label, title, text) are not dimmed: their colours follow the page instead (CSS in CASE_M).
     Their section stays dimmed except for the path down to the heading. */
  [].forEach.call(document.querySelectorAll('[style*="text-align:center"]>h2'),function(h){
    var box=h.parentElement,top=box;
    while(top&&top!==document.body&&!top.classList.contains('kdx'))top=top.parentElement;
    if(!top||top===document.body||top.contains(tp))return;
    top.classList.remove('kdx');
    for(var el=box;el&&el!==top;el=el.parentElement){
      var sib=el.parentElement.children;
      for(var i=0;i<sib.length;i++){
        var s=sib[i];
        if(s===el||SKIP[s.tagName]||s.tagName==='STYLE')continue;
        s.classList.add('kdx');
      }
    }
    var sib2=top.children;
    for(var j=0;j<sib2.length;j++){var c=sib2[j];if(c.contains(box)||SKIP[c.tagName])continue;c.classList.add('kdx');}
  });
  var st=document.createElement('style');document.head.appendChild(st);
  var last=-1,raf=0;
  function clamp(v){return v<0?0:v>1?1:v}
  function update(){
    raf=0;
    var r=tp.getBoundingClientRect(),h=r.height,vh=innerHeight;if(!h)return;
    var ramp=Math.min(.4*h,.35*vh);
    var enter=clamp((vh-r.top-.2*h)/ramp),leave=clamp((r.bottom-.2*h)/ramp);
    var p=Math.round(Math.min(enter,leave)*500)/500;
    if(p===last)return;last=p;
    st.textContent=':root{--kd:'+p+'}';
    R.classList.toggle('kdon',p>0); /* the dark rules apply only while this is set (CASE_M) */
  }
  function req(){if(!raf)raf=requestAnimationFrame(update)}
  addEventListener('scroll',req,{passive:true});addEventListener('resize',req);addEventListener('load',req);update();
})();

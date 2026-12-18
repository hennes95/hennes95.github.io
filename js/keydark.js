/* Key moment (19 Dec rule): while the "problem behind" step (.tp) crosses the middle of the screen, the case page's
   mount script sets #proc.kd. Everything else on the page then dims (class .kdx, CSS in the build's CASE_M):
   every sibling of the step and of each of its ancestors, up to the page root. The step stays as it is; so do the
   top bar and the fixed bars. Uses classes only, never el.style (see rules/CASE-RULES.md).
   Legacy: pages built before 19 Dec (the encrypted Aleph Alpha page until its rebuild) toggle #proc.dk, which still
   turns the page dark through html.kdk. */
(function(){
  var p=document.getElementById('proc');if(!p)return;
  var R=document.documentElement, tp=document.querySelector('.tp');
  var SKIP={SCRIPT:1,STYLE:1,HEADER:1,LINK:1,TEMPLATE:1};
  if(tp){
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
  }
  function sync(){
    R.classList.toggle('kdon',p.classList.contains('kd'));
    R.classList.toggle('kdk',p.classList.contains('dk'));
  }
  new MutationObserver(sync).observe(p,{attributes:true,attributeFilter:['class']});sync();
})();

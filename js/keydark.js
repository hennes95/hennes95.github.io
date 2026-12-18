/* Key moment (18 Dec rule): while the "problem behind" step (#proc.dk) is in view, the whole page goes dark:
   top bar, the process section and whatever of the neighbouring sections is on screen. */
(function(){
  var p=document.getElementById('proc');if(!p)return;
  var R=document.documentElement;
  function sync(){R.classList.toggle('kdk',p.classList.contains('dk'));}
  new MutationObserver(sync).observe(p,{attributes:true,attributeFilter:['class']});sync();
})();

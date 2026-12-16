/* Phones: the top bar slides away while you scroll down and comes back as soon as you scroll up. */
(function(){
  var mq=window.matchMedia('(max-width:760px)'),h=document.querySelector('header');if(!h)return;
  var st=document.createElement('style');
  st.textContent='@media (max-width:760px){header{transition:transform .3s cubic-bezier(.3,.7,.2,1)}header.hdr-up{transform:translateY(-100%)}}@media (prefers-reduced-motion:reduce){header{transition:none!important}}';
  document.head.appendChild(st);
  var last=window.scrollY,ticking=false;
  function open(){return !!h.querySelector('[aria-expanded="true"]')||document.documentElement.classList.contains('menu-open')}
  function update(){ticking=false;var y=window.scrollY,d=y-last;
    if(!mq.matches||open()||y<h.offsetHeight){h.classList.remove('hdr-up')}
    else if(d>6){h.classList.add('hdr-up')}
    else if(d<-6){h.classList.remove('hdr-up')}
    if(Math.abs(d)>6||y<h.offsetHeight)last=y}
  window.addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(update)}},{passive:true});
  h.addEventListener('focusin',function(){h.classList.remove('hdr-up')});
})();

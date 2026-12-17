/* Aliado film: full-width 16:9 block with the YouTube thumbnail.
   Click swaps in the YouTube player (no-cookie domain) and starts it in place. */
(function(){
  var css='.vf-btn img{transition:transform .5s cubic-bezier(.3,.7,.2,1)}.vf-btn .vb-play{transition:background-color .2s ease,color .2s ease}'
   +'.vf-btn:hover img,.vf-btn:focus-visible img{transform:scale(1.02)}.vf-btn:hover .vb-play,.vf-btn:focus-visible .vb-play{background:#F6F6F3!important;color:#121212!important}'
   +'.vf-btn:focus-visible{outline:2px solid #2B4BFF;outline-offset:-2px}.vf iframe{position:absolute;inset:0;width:100%;height:100%;border:0;display:block}'
   +'@media (max-width:760px){.vf .vb-play{width:64px!important;height:64px!important;margin:-32px 0 0 -32px!important}}'
   +'@media (prefers-reduced-motion:reduce){.vf-btn img{transition:none}}';
  var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
  var TOP=true;try{TOP=window.top===window.self}catch(e){TOP=false}
  var EMBED=TOP&&/^https?:$/.test(location.protocol)&&location.origin!=='null'&&!/claudeusercontent\.com$|claude\.ai$|claude\.site$/.test(location.hostname);
  function init(){
    document.querySelectorAll('.vf').forEach(function(v){
      if(v.dataset.vb)return;v.dataset.vb=1;
      var id=v.dataset.yt,b=v.querySelector('.vf-btn'),im=b&&b.querySelector('img');
      function fb(){if(/maxres/.test(im.src))im.src='https://i.ytimg.com/vi/'+id+'/hqdefault.jpg';else if(v.dataset.poster&&im.getAttribute('src')!==v.dataset.poster)im.src=v.dataset.poster;else im.style.visibility='hidden'}
      if(im){im.addEventListener('error',fb);im.addEventListener('load',function(){if(im.naturalWidth<=120&&/ytimg/.test(im.src))fb()});if(im.complete&&!im.naturalWidth)fb();}
      if(b)b.addEventListener('click',function(){
        /* YouTube refuses embeds without a referrer (error 153). Sandboxed previews send none, so open YouTube there instead. */
        if(!EMBED){window.open('https://www.youtube.com/watch?v='+id,'_blank','noopener');return;}
        v.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0&modestbranding=1&playsinline=1&origin='+encodeURIComponent(location.origin)+'" title="Aliado in use" referrerpolicy="strict-origin-when-cross-origin" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>';
        var f=v.querySelector('iframe');f&&f.focus();
      });
    });
  }
  var n=0,iv=setInterval(function(){init();if(++n>12)clearInterval(iv)},250);
})();

/* "Watch Aliado in use": opens the film in an on-brand dialog.
   Set YT to the YouTube video id (and LEN to its length) to play it from YouTube;
   until then the dialog plays the clip that ships with the site. */
(function(){
  var YT='aMFVna6gicA', LEN='3m 28s';
  var css='.vbar a{cursor:pointer}.vbar a:focus-visible{outline:2px solid #2B4BFF;outline-offset:-2px}.vb-th img{transition:transform .5s cubic-bezier(.3,.7,.2,1)}.vb-play,.vb-cta{transition:background-color .2s ease,color .2s ease}.vbar a:hover .vb-th img,.vbar a:focus-visible .vb-th img{transform:scale(1.03)}.vbar a:hover .vb-play,.vbar a:focus-visible .vb-play{background:#F6F6F3!important;color:#121212!important}.vbar a:hover .vb-cta,.vbar a:focus-visible .vb-cta{color:#121212!important}@media (prefers-reduced-motion:reduce){.vb-th img{transition:none}}'
   +'.vdlg{position:fixed;inset:0;z-index:200;display:none;align-items:center;justify-content:center;background:rgba(18,18,18,.94);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);padding:24px}'
   +'.vdlg.on{display:flex;animation:vdIn .25s ease}@keyframes vdIn{from{opacity:0}to{opacity:1}}@media (prefers-reduced-motion:reduce){.vdlg.on{animation:none}}'
   +'.vdlg-box{width:min(1184px,100%);border:1px solid rgba(255,255,255,.14);background:#121212}'
   +'.vdlg-top{display:flex;align-items:center;justify-content:space-between;height:56px;padding:0 0 0 24px;border-bottom:1px solid rgba(255,255,255,.14);font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text",Inter,system-ui,sans-serif;font-size:12px;line-height:16px;font-weight:500;letter-spacing:1px;text-transform:uppercase;color:#A9AAA3}'
   +'.vdlg-x{width:56px;height:56px;display:flex;align-items:center;justify-content:center;background:none;border:0;border-left:1px solid rgba(255,255,255,.14);color:#F6F6F3;cursor:pointer}.vdlg-x:hover{background:#F6F6F3;color:#121212}'
   +'.vdlg-v{position:relative;aspect-ratio:16/9;background:#000}.vdlg-v iframe,.vdlg-v video{position:absolute;inset:0;width:100%;height:100%;border:0;display:block}'
   +'@media (max-width:760px){.vdlg{padding:0}.vdlg-box{border-left:0;border-right:0}}';
  var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
  var dlg,vbox,last;
  function build(){
    dlg=document.createElement('div');dlg.className='vdlg';dlg.setAttribute('role','dialog');dlg.setAttribute('aria-modal','true');dlg.setAttribute('aria-label','Aliado in use');
    dlg.innerHTML='<div class="vdlg-box"><div class="vdlg-top"><span>Aliado in use</span><button class="vdlg-x" type="button" aria-label="Close video"><svg width="20" height="20" viewBox="0 0 256 256" aria-hidden="true"><path d="M200 56 56 200M56 56l144 144" stroke="currentColor" stroke-width="16" stroke-linecap="round"/></svg></button></div><div class="vdlg-v"></div></div>';
    document.body.appendChild(dlg);vbox=dlg.querySelector('.vdlg-v');
    dlg.addEventListener('click',function(e){if(e.target===dlg)close()});
    dlg.querySelector('.vdlg-x').addEventListener('click',close);
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&dlg.classList.contains('on'))close()});
  }
  function open(a){
    if(!dlg)build();last=a;
    vbox.innerHTML=YT?'<iframe src="https://www.youtube-nocookie.com/embed/'+YT+'?autoplay=1&rel=0&modestbranding=1" title="Aliado in use" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>'
      :'<video src="'+a.dataset.vsrc+'" poster="'+a.dataset.vposter+'" controls autoplay playsinline></video>';
    dlg.classList.add('on');document.documentElement.style.overflow='hidden';dlg.querySelector('.vdlg-x').focus();
  }
  function close(){dlg.classList.remove('on');vbox.innerHTML='';document.documentElement.style.overflow='';last&&last.focus()}
  function init(){
    document.querySelectorAll('.vbar a').forEach(function(a){
      if(a.dataset.vb)return;a.dataset.vb=1;
      if(YT)a.href='https://www.youtube.com/watch?v='+YT;
      var l=a.querySelector('.vb-len');if(l)l.textContent=LEN;
      a.addEventListener('click',function(e){e.preventDefault();open(a)});
    });
  }
  var n=0,iv=setInterval(function(){init();if(++n>12)clearInterval(iv)},250);
})();

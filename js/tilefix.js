/* Flip tiles split one face into 12 windows, which renders text with hairline
   seams and 1px shifts. At rest, show the whole face as one layer on top; hide it
   the moment a flip starts and bring the matching face back when all tiles land. */
(function(){
  function faceContent(face){var w=face.querySelector('.tf-w')||face.querySelector(WSEL);return w&&w.firstElementChild}
  function setup(){
    var flips=[].slice.call(document.querySelectorAll('.ft-i, [aria-hidden="true"] > span > span[style*="preserve-3d"]'));
    var hosts=new Map();
    flips.forEach(function(f){var faces=f.children;if(faces.length<2||!faceContent(faces[0]))return;var host=f.parentElement.parentElement;if(!hosts.has(host))hosts.set(host,[]);hosts.get(host).push(f)});
    hosts.forEach(function(fl,host){
      if(host.dataset.tf)return;host.dataset.tf='1';
      if(getComputedStyle(host).position==='static')host.style.position='relative';
      /* the resting layer copies the first tile's face window exactly (position and width),
         so text wraps at the same width while flipping and at rest: no reflow, no jump */
      function mk(face){var w=face.querySelector('.tf-w')||face.querySelector(WSEL);if(!w||!w.firstElementChild)return null;var o=document.createElement('div');o.setAttribute('aria-hidden','true');o.className='tf-o';var b=w.cloneNode(true);b.className='tf-b';o.appendChild(b);host.appendChild(o);o._w=w;o._place=function(){place(o)};place(o);return o}
      function place(o){var w=o._w,cs=getComputedStyle(w),t=fl[0].parentElement.getBoundingClientRect(),h=host.getBoundingClientRect(),b=o.firstChild;
        b.style.setProperty('left',(t.left-h.left+parseFloat(cs.left))+'px','important');b.style.setProperty('top',(t.top-h.top+parseFloat(cs.top))+'px','important');
        b.style.setProperty('width',cs.width,'important');b.style.setProperty('height',cs.height,'important')}
      var front=mk(fl[0].children[0]),back=mk(fl[0].children[1]);
      var moving=0,timer=0;
      function flipped(){var t=getComputedStyle(fl[0]).transform;if(!t||t==='none')return false;var m=t.match(/matrix3d\(([^,]+)/)||t.match(/matrix\(([^,]+)/);return m&&parseFloat(m[1])<0}
      function hide(){front&&(front.style.visibility='hidden');back&&(back.style.visibility='hidden')}
      function settle(){clearTimeout(timer);timer=setTimeout(function(){if(moving>0)return;var f=flipped();if(front)front.style.visibility=f?'hidden':'visible';if(back)back.style.visibility=f?'visible':'hidden'},30)}
      fl.forEach(function(f){
        f.addEventListener('transitionrun',function(e){if(e.target!==f||e.propertyName!=='transform')return;moving++;hide()});
        f.addEventListener('transitionend',function(e){if(e.target!==f||e.propertyName!=='transform')return;moving=Math.max(0,moving-1);settle()});
        f.addEventListener('transitioncancel',function(e){if(e.target!==f||e.propertyName!=='transform')return;moving=Math.max(0,moving-1);settle()});
      });
      settle();
    });
  }
  /* A face turned away is only hidden by backface-visibility, and Chrome on Mac can still
     leak its edge pixels as 1px lines across the grid. Once a tile lands, hide the face
     that points away completely; show both again while the tile moves. */
  function isFlipped(f){var t=getComputedStyle(f).transform;if(!t||t==='none')return false;var m=t.match(/matrix3d\(([^,]+)/)||t.match(/matrix\(([^,]+)/);return !!m&&parseFloat(m[1])<0}
  function rest(f){var c=f.children;if(c.length<2)return;var a=isFlipped(f);c[0].classList.toggle('tf-away',a);c[1].classList.toggle('tf-away',!a)}
  var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function faces(){
    if(still)return; /* without transitions there are no events to restore a face, so leave them be */
    [].slice.call(document.querySelectorAll('.ft-i, [aria-hidden="true"] > span > span[style*="preserve-3d"]')).forEach(function(f){
      if(f.dataset.tfa||f.children.length<2)return;f.dataset.tfa='1';
      f.addEventListener('transitionrun',function(e){if(e.target!==f||e.propertyName!=='transform')return;f.children[0].classList.remove('tf-away');f.children[1].classList.remove('tf-away')});
      f.addEventListener('transitionend',function(e){if(e.target!==f||e.propertyName!=='transform')return;rest(f)});
      rest(f);
    });
  }
  /* Hero grid: at rest, draw the visible faces flat (no 3D layers at all), so the GPU has
     nothing to leak; the real 3D tiles take over again while they move. */
  function hero(){
    if(still)return;
    [].slice.call(document.querySelectorAll('span[style*="perspective"] > span[style*="preserve-3d"]')).forEach(function(f){
      var g=f.parentElement.parentElement;if(!g||g.dataset.tfh)return;
      var tiles=[].slice.call(g.querySelectorAll(':scope > span > span[style*="preserve-3d"]'));
      if(getComputedStyle(g).display!=='grid'||tiles.length<12)return;g.dataset.tfh='1';
      var moving=0,timer=0,flat=null;
      function drop(){if(flat){flat.remove();flat=null}tiles.forEach(function(t){t.classList.remove('tf-hid')})}
      function build(){
        drop();var cs=getComputedStyle(g);
        flat=document.createElement('div');flat.setAttribute('aria-hidden','true');flat.className='tf-flat';
        flat.style.cssText='position:absolute;inset:0;z-index:1;pointer-events:none;display:grid;grid-template-columns:'+cs.gridTemplateColumns+';grid-template-rows:'+cs.gridTemplateRows+';gap:'+cs.gap+';background:transparent';
        tiles.forEach(function(t){var cell=document.createElement('span');cell.style.cssText='position:relative;display:block;overflow:hidden';
          var face=t.children[isFlipped(t)?1:0].cloneNode(true);face.classList.remove('tf-away');face.style.transform='none';cell.appendChild(face);flat.appendChild(cell)});
        mo.disconnect();g.appendChild(flat);tiles.forEach(function(t){t.classList.add('tf-hid')});watch()}
      var raf=0,mo=new MutationObserver(function(rs){
        if(!rs.some(function(r){return !(flat&&flat.contains(r.target))&&!(r.type==='attributes'&&r.attributeName==='class'&&tiles.indexOf(r.target)>-1)}))return;
        if(moving>0)return;cancelAnimationFrame(raf);raf=requestAnimationFrame(function(){if(moving===0&&flat)build()})});
      function watch(){tiles.forEach(function(t){mo.observe(t,{attributes:true,childList:true,characterData:true,subtree:true})});mo.observe(g,{attributes:true,attributeFilter:['style']})}
      watch();
      function settle(){clearTimeout(timer);timer=setTimeout(function(){if(moving>0)return;build()},40)}
      tiles.forEach(function(t){
        t.addEventListener('transitionrun',function(e){if(e.target!==t||e.propertyName!=='transform')return;moving++;drop()});
        t.addEventListener('transitionend',function(e){if(e.target!==t||e.propertyName!=='transform')return;moving=Math.max(0,moving-1);settle()});
        t.addEventListener('transitioncancel',function(e){if(e.target!==t||e.propertyName!=='transform')return;moving=Math.max(0,moving-1);settle()});
      });
      settle();
      window.addEventListener('resize',function(){if(flat&&!moving)build()});
    });
  }
  /* Every flip tile shows a slice of one shared face through a "window". Size and place each
     window in px from the card it belongs to, so the text lines up across tiles and with the
     resting layer whatever CSS (overlaps, gaps, negative margins) the tiles use. Works for any
     tile grid on any page. */
  var WSEL='[style*="width:300%"],[style*="width:calc(300%"]';
  function wins(){
    [].slice.call(document.querySelectorAll(WSEL+',.tf-w')).forEach(function(w){
      if(w.closest('.tf-o')||w.closest('.tf-flat'))return;
      var face=w.parentElement,tile=face&&face.parentElement&&face.parentElement.parentElement;if(!tile)return;
      var host=tile.parentElement;if(tile.parentElement&&getComputedStyle(tile.parentElement).display==='grid'&&tile.parentElement.getAttribute('aria-hidden')==='true')host=tile.parentElement.parentElement;
      w.classList.add('tf-w');
      var t=tile.getBoundingClientRect(),h=host.getBoundingClientRect();if(!h.width||!t.width)return;
      w.style.setProperty('left',(h.left-t.left)+'px','important');w.style.setProperty('top',(h.top-t.top)+'px','important');
      w.style.setProperty('width',h.width+'px','important');w.style.setProperty('height',h.height+'px','important');
    });
  }
  var st=document.createElement('style');st.textContent='.tf-hid>*{visibility:hidden!important}.tf-away{visibility:hidden!important}.tf-o{position:absolute;inset:0;z-index:2;pointer-events:none;overflow:hidden;visibility:hidden}.tf-b{position:absolute!important;transform:none!important;box-sizing:border-box}';document.head.appendChild(st);
  /* test switches: ?tf=off | nohero | noov | nofaces (comma-separated) */
  var TF=(location.search.match(/[?&]tf=([^&]*)/)||[,''])[1].split(',');
  if(TF.indexOf('off')>-1)return;
  function run(){wins();if(TF.indexOf('noov')<0)setup();if(TF.indexOf('nofaces')<0)faces();if(TF.indexOf('nohero')<0)hero()}
  var n=0,iv=setInterval(function(){run();if(++n>20)clearInterval(iv)},250);
  window.addEventListener('load',run);
  var rz=0;window.addEventListener('resize',function(){clearTimeout(rz);rz=setTimeout(function(){wins();[].slice.call(document.querySelectorAll('.tf-o')).forEach(function(o){o._w&&o._place&&o._place()})},60)});
})();

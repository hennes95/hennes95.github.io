/* Flip tiles split one face into 12 windows, which renders text with hairline
   seams and 1px shifts. At rest, show the whole face as one layer on top; hide it
   the moment a flip starts and bring the matching face back when all tiles land. */
(function(){
  function faceContent(face){var w=face.querySelector('[style*="width:300%"]');return w&&w.firstElementChild}
  function setup(){
    var flips=[].slice.call(document.querySelectorAll('.ft-i, [aria-hidden="true"] > span > span[style*="preserve-3d"]'));
    var hosts=new Map();
    flips.forEach(function(f){var faces=f.children;if(faces.length<2||!faceContent(faces[0]))return;var host=f.parentElement.parentElement;if(!hosts.has(host))hosts.set(host,[]);hosts.get(host).push(f)});
    hosts.forEach(function(fl,host){
      if(host.dataset.tf)return;host.dataset.tf='1';
      if(getComputedStyle(host).position==='static')host.style.position='relative';
      function mk(face){var c=faceContent(face);if(!c)return null;var o=document.createElement('div');o.setAttribute('aria-hidden','true');o.className='tf-o';o.appendChild(c.cloneNode(true));host.appendChild(o);return o}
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
  var st=document.createElement('style');st.textContent='.tf-o{position:absolute;inset:0;z-index:2;pointer-events:none;overflow:hidden;visibility:hidden}';document.head.appendChild(st);
  var n=0,iv=setInterval(function(){setup();if(++n>20)clearInterval(iv)},250);
  window.addEventListener('load',setup);
})();

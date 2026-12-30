(function(){
  var hdr=document.querySelector('.hdr'),burger=document.querySelector('.burger'),mnav=document.getElementById('mnav');
  function onScroll(){hdr.classList.toggle('scrolled',window.scrollY>8);}
  addEventListener('scroll',onScroll,{passive:true});onScroll();
  // LINE buttons on phones: open the chat with the first message already typed in (LINE for PC can't; there the link shows a QR code)
  if(/iPhone|iPad|iPod|Android/i.test(navigator.userAgent)||(/Macintosh/.test(navigator.userAgent)&&navigator.maxTouchPoints>1))
    [].forEach.call(document.querySelectorAll('a[data-line-msg]'),function(a){a.href='https://line.me/R/oaMessage/%40shiptolive/?'+encodeURIComponent(a.getAttribute('data-line-msg'));});
  // desktop dropdowns
  var dds=[].slice.call(document.querySelectorAll('.nav .dd'));
  function closeAll(except){dds.forEach(function(d){if(d!==except){var b=d.querySelector('button');b.setAttribute('aria-expanded','false');d.querySelector('.menu').classList.remove('open');}});}
  dds.forEach(function(d){
    var b=d.querySelector('button'),m=d.querySelector('.menu');
    b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';closeAll(d);b.setAttribute('aria-expanded',String(!o));m.classList.toggle('open',!o);});
    d.addEventListener('keydown',function(e){if(e.key==='Escape'&&m.classList.contains('open')){closeAll();b.focus();}});
    d.addEventListener('focusout',function(e){if(!d.contains(e.relatedTarget)){b.setAttribute('aria-expanded','false');m.classList.remove('open');}});
    if(matchMedia('(hover: hover)').matches){
      var tm;d.addEventListener('mouseenter',function(){clearTimeout(tm);closeAll(d);b.setAttribute('aria-expanded','true');m.classList.add('open');});
      d.addEventListener('mouseleave',function(){tm=setTimeout(function(){b.setAttribute('aria-expanded','false');m.classList.remove('open');},180);});
    }
  });
  document.addEventListener('click',function(e){if(!e.target.closest('.nav .dd'))closeAll();});
  // phone menu
  function setMenu(open){
    burger.setAttribute('aria-expanded',String(open));mnav.hidden=!open;document.body.classList.toggle('menu-open',open);
    // keep Tab inside the header + open menu: everything else on the page is inert while it is open
    [].forEach.call(document.body.children,function(el){if(el!==hdr&&el!==mnav&&el.tagName!=='SCRIPT'){if(open)el.setAttribute('inert','');else el.removeAttribute('inert');}});
    if(open){var f=mnav.querySelector('button,a');f&&f.focus();}
  }
  burger.addEventListener('click',function(){setMenu(burger.getAttribute('aria-expanded')!=='true');});
  document.addEventListener('keydown',function(e){
    if(e.key!=='Tab'||mnav.hidden)return;
    var items=[].filter.call(mnav.querySelectorAll('a,button'),function(x){return x.offsetParent!==null;});
    var last=items[items.length-1];
    if(!e.shiftKey&&document.activeElement===last){e.preventDefault();burger.focus();}
    else if(e.shiftKey&&document.activeElement===burger){e.preventDefault();last&&last.focus();}
  });
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!mnav.hidden){setMenu(false);burger.focus();}});
  mnav.addEventListener('click',function(e){var a=e.target.closest('a');if(a)setMenu(false);});
  [].forEach.call(mnav.querySelectorAll('.grp > button'),function(b){
    b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));document.getElementById(b.getAttribute('aria-controls')).hidden=o;});
  });
  addEventListener('resize',function(){if(innerWidth>1079&&!mnav.hidden)setMenu(false);});
  // in-page links: move focus to the target heading after the smooth scroll
  document.addEventListener('click',function(e){
    var a=e.target.closest('a[href^="#"]');if(!a)return;var id=a.getAttribute('href').slice(1);var el=id&&document.getElementById(id);if(!el)return;
    var f=a.getAttribute('data-focus')?document.getElementById(a.getAttribute('data-focus')):el;
    if(!f.hasAttribute('tabindex'))f.setAttribute('tabindex','-1');
    setTimeout(function(){f.focus({preventScroll:true});},matchMedia('(prefers-reduced-motion: reduce)').matches?0:450);
  });
  // reveal once
  var rv=document.querySelectorAll('.rv');
  if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches){[].forEach.call(rv,function(x){x.classList.add('in');});return;}
  var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}});},{rootMargin:'0px 0px -8% 0px'});
  [].forEach.call(rv,function(x){io.observe(x);});
})();

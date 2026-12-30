// Home demos: hero pictures (S01), sample report (S02) and admin screens on the software, business systems, AI support and AI SEO cards (S03). Shows each [data-k] in turn while on screen, then rests on the finished state.
// Pause / resume / replay button. Styles: motion.css.
(function(){
  function play(sel,waits,rounds,step){  // waits[n] = pause before step n+1; the last one is the rest between rounds; step(n) runs with each step
    var box=document.querySelector(sel);
    if(!box)return;
    var els=[].slice.call(box.querySelectorAll('[data-k]')),btn=box.querySelector('[data-pause]'),L=btn.dataset,last=waits.length-1;
    function show(n){els.forEach(function(e){e.classList.toggle('on',+e.getAttribute('data-k')<=n);});if(step)step(n);}
    if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches){show(last);return function(){};}
    var n=0,round=1,timer=0,seen=false,paused=false,done=false;
    function next(){
      timer=0;
      if(n<last)show(++n);
      else{round++;n=0;show(0);}
      if(n===last&&round>=rounds){done=true;sync();return;}
      timer=setTimeout(next,waits[n]);
    }
    function sync(){
      var run=seen&&!paused&&!done;
      box.classList.toggle('hold',!run);
      if(run&&!timer)timer=setTimeout(next,waits[n]);
      if(!run&&timer){clearTimeout(timer);timer=0;}
      btn.textContent=done?L.replay:paused?L.play:L.pause;
    }
    btn.addEventListener('click',function(){if(done){done=false;paused=false;n=0;show(0);}else paused=!paused;sync();});
    show(0);box.classList.add('live');btn.hidden=false;
    new IntersectionObserver(function(es){seen=es[es.length-1].isIntersecting;sync();},{threshold:.2}).observe(box.querySelector('[data-watch]')||box);
    return function(){n=last;done=true;show(last);sync();};  // jump to the finished state
  }
  play('.hx',[1300,800,800,900,1700,1300,1000,5000],3);
  (function(){  // report: runs through the four AIs; pressing one stops the run and shows its numbers
    var box=document.querySelector('.rp');
    if(!box)return;
    var d=JSON.parse(box.getAttribute('data-rp')),tabs=[].slice.call(box.querySelectorAll('.rp-tab')),bars=box.querySelectorAll('.rp-v'),say=box.querySelector('.rp-say');
    function pick(i,wait){
      tabs.forEach(function(b,k){b.setAttribute('aria-pressed',k===i);});
      [].forEach.call(bars,function(b,k){var v=wait?0:d.ais[i][k];b.firstChild.style.width=v*10+'%';b.lastChild.textContent=d.num.replace('{n}',v);});
      say.className='rp-say'+(wait?'':d.ais[i][2]?' yes':' no');
      if(wait)say.textContent=d.wait;else say.innerHTML=d.ais[i][3];
    }
    var finish=play('.rp',[900,1700,1700,1700,1700,700,700,6000],3,function(n){if(n<5)pick(n?n-1:0,!n);});
    tabs.forEach(function(b,i){b.addEventListener('click',function(){finish();say.setAttribute('aria-live','polite');pick(i);});});
  })();
  play('#svc-software .sw',[3000,3000,3000,4500],3);
  play('#svc-ai .sw',[900,1200,1200,2800,4500],3);
  play('#svc-crm .sw',[3200,3200,3000,4500],3);
  play('#svc-seo .sw',[3200,3200,4500],3);
<<<<<<< HEAD
  play('.case .sw',[3000,3000,3000,4500],3);  // Tadapop admin card on inner pages
=======
  play('.kw',[700,1500,1700,1800,6000],3);  // keywords first (keyword_method.py): home and /website/
>>>>>>> origin/main
  play('.db',[500,1300,1300,1900,5000],3);  // LINE AI page
})();

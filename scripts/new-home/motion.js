// Home hero pictures (S01): shows each [data-k] in turn, three rounds, then rests on the finished state. Pause / replay button.
(function(){
  var box=document.querySelector('.hx');
  if(!box)return;
  var els=[].slice.call(box.querySelectorAll('[data-k]')),btn=box.querySelector('.hx-btn'),L=btn.dataset;
  function show(n){els.forEach(function(e){e.classList.toggle('on',+e.getAttribute('data-k')<=n);});}
  if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches){show(9);return;}
  var waits=[1300,800,800,900,1700,1300,1000,5000],ROUNDS=3,n=0,round=1,timer=0,seen=false,paused=false,done=false;
  function next(){
    timer=0;
    if(n<7)show(++n);
    else if(round<ROUNDS){round++;n=0;show(0);}
    else{done=true;sync();return;}
    timer=setTimeout(next,waits[n]);
  }
  function sync(){
    var run=seen&&!paused&&!done;
    box.classList.toggle('hold',!run);
    if(run&&!timer)timer=setTimeout(next,waits[n]);
    if(!run&&timer){clearTimeout(timer);timer=0;}
    btn.textContent=done?L.replay:paused?L.play:L.pause;
  }
  btn.addEventListener('click',function(){if(done){done=false;paused=false;n=0;round=ROUNDS;show(0);}else paused=!paused;sync();});
  box.classList.add('live');btn.hidden=false;
  new IntersectionObserver(function(es){seen=es[es.length-1].isIntersecting;sync();},{threshold:.2}).observe(box);
})();
// Home AI answer demo (S02): plays its three questions once while on screen, with pause / replay. Styles: motion.css.
(function(){
  var box=document.querySelector('.aid');
  if(!box||!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var scenes=JSON.parse(box.getAttribute('data-scenes')),btn=box.querySelector('.aid-btn'),L=btn.dataset;
  var q=box.querySelector('.aid-q span'),you=box.querySelector('.aid-tag'),why=box.querySelector('.aid-why');
  var steps=[],at=0,timer=0,seen=false,paused=false;
  function stage(n){return function(){box.setAttribute('data-s',n);};}
  scenes.forEach(function(s){
    steps.push([function(){stage(0)();q.textContent='';you.textContent=s[1];why.textContent=s[2];},450]);
    for(var i=1;i<=s[0].length;i++)(function(i){steps.push([function(){q.textContent=s[0].slice(0,i);},s[0].length>30?32:70]);})(i);
    steps.push([function(){},350],[stage(1),1300],[stage(2),500],[stage(3),1100],[stage(4),700],[stage(5),3200]);
  });
  function label(){btn.textContent=at>=steps.length?L.replay:paused?L.play:L.pause;}
  function next(){
    timer=0;
    if(at>=steps.length){label();return;}
    var s=steps[at++];s[0]();timer=setTimeout(next,s[1]);
  }
  function sync(){
    var run=seen&&!paused&&at<steps.length;
    box.classList.toggle('hold',!run);
    if(run&&!timer)next();
    if(!run&&timer){clearTimeout(timer);timer=0;}
    label();
  }
  btn.addEventListener('click',function(){if(at>=steps.length&&!timer){at=0;paused=false;}else paused=!paused;sync();});
  q.textContent='';box.setAttribute('data-s',0);box.classList.add('live');btn.hidden=false;
  new IntersectionObserver(function(es){seen=es[es.length-1].isIntersecting;sync();},{threshold:.35}).observe(box);
})();

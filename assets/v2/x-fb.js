/* /facebook-ai/ and /instagram-ai/ pages only (zh + en): hero chat sequence, night comparison, one-Q&A diagram, start steps.
   Styles in x-fb.css. With prefers-reduced-motion or no IntersectionObserver this script does nothing and the page stays static. */
(function () {
  'use strict';
  var d = document;
  if (!('IntersectionObserver' in window)) return;
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  function all(sel, root) { return Array.prototype.slice.call((root || d).querySelectorAll(sel)); }

  /* Hero chat: customer bubble, typing dots, AI reply. Resets when it leaves the screen and replays on re-entry. */
  var chat = d.querySelector('.lc.fbm.fbx');
  if (chat) {
    var rows = all('.lc-r', chat), fast = chat.querySelector('.fb-fast'), note = chat.querySelector('.lc-note');
    var timers = [], playing = false;
    rows.forEach(function (r) {
      if (!r.classList.contains('a')) return;
      var t = d.createElement('span'); t.className = 'fb-ty'; t.innerHTML = '<i></i><i></i><i></i>'; r.appendChild(t);
    });
    chat.classList.add('fbx-on');
    var reset = function () {
      timers.forEach(clearTimeout); timers = []; playing = false;
      rows.concat([fast, note]).forEach(function (el) { if (el) el.classList.remove('on', 'ty'); });
    };
    var play = function () {
      if (playing) return;
      playing = true;
      var at = 500;
      var later = function (fn) { timers.push(setTimeout(fn, at)); };
      rows.forEach(function (r, i) {
        if (r.classList.contains('a')) {
          later(function () { r.classList.add('ty'); });
          at += 1300;
          later(function () { r.classList.remove('ty'); r.classList.add('on'); });
          if (fast && i === 1) { at += 450; later(function () { fast.classList.add('on'); }); }
          at += 1300;
        } else {
          later(function () { r.classList.add('on'); });
          at += 800;
        }
      });
      at -= 600;
      if (note) later(function () { note.classList.add('on'); });
    };
    new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) reset();
        else if (en.intersectionRatio >= 0.35) play();
      });
    }, { threshold: [0, 0.35] }).observe(chat);
  }

  /* Night comparison: both timelines play once; the waiting time counts up. */
  var en = (d.documentElement.lang || '').toLowerCase().indexOf('en') === 0;
  function fmt(min) { var h = Math.floor(min / 60), m = min % 60; return en ? h + ' h ' + m + ' min' : h + ' 小時 ' + m + ' 分'; }
  all('.fb-cmp').forEach(function (cmp) {
    cmp.classList.add('fbx-on');
    var o = new IntersectionObserver(function (es) {
      if (!es[0].isIntersecting) return;
      o.disconnect();
      cmp.classList.add('go');
      var b = cmp.querySelector('[data-fb-min]');
      if (!b) return;
      var total = parseInt(b.getAttribute('data-fb-min'), 10), t0 = 0;
      if (!total) return;
      setTimeout(function () {
        requestAnimationFrame(function step(ts) {
          if (!t0) t0 = ts;
          var k = Math.min(1, (ts - t0) / 1400);
          b.textContent = fmt(Math.round(total * (1 - Math.pow(1 - k, 3))));
          if (k < 1) requestAnimationFrame(step);
        });
      }, 2300);
    }, { threshold: 0.3 });
    o.observe(cmp);
  });

  /* One-Q&A diagram: loop only while it is on screen. */
  all('.fb-hub').forEach(function (hub) {
    new IntersectionObserver(function (es) { hub.classList.toggle('go', es[0].isIntersecting); }, { threshold: 0.25 }).observe(hub);
  });

  /* Start steps: the rail fills and each step lights up as it passes 62% of the screen height. */
  all('.fb-steps').forEach(function (list) {
    var items = all('li', list), queued = false, live = false;
    if (!items.length) return;
    list.classList.add('fbx-on');
    function draw() {
      queued = false;
      var line = window.innerHeight * 0.62;
      var ys = items.map(function (li) { return li.getBoundingClientRect().top + 35; });
      items.forEach(function (li, i) {
        li.classList.toggle('on', ys[i] <= line);
        if (i < items.length - 1) {
          var f = (line - ys[i]) / (ys[i + 1] - ys[i]);
          li.style.setProperty('--f', (f < 0 ? 0 : f > 1 ? 1 : f).toFixed(3));
        }
      });
    }
    function tick() { if (live && !queued) { queued = true; requestAnimationFrame(draw); } }
    new IntersectionObserver(function (es) { live = es[0].isIntersecting; tick(); }, { rootMargin: '20% 0px 20% 0px' }).observe(list);
    addEventListener('scroll', tick, { passive: true });
    addEventListener('resize', tick);
    draw();
  });
})();

/* 「預約開通」 opens the admin reservation checkout (no payment) once it is open
   (GET /api/subscribe/status → {fb}). Until then, or if the request fails, the buttons keep going to #contact. */
(function () {
  var btns = document.querySelectorAll('a[data-fb-reserve]');
  if (!btns.length || !window.fetch) return;
  var api = 'https://admin.shiptolive.com';
  fetch(api + '/api/subscribe/status', { credentials: 'omit' })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (s) {
      if (!s || s.fb !== true) return;
      for (var i = 0; i < btns.length; i++) btns[i].href = api + '/subscribe/facebook';
    })
    .catch(function () {});
})();

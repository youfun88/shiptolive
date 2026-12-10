/* /instagram-ai/ (zh + en) only: playful motion layer with the orange AI helper mascot. Styles in x-ig-b.css.
   Draws the decorative mascot scenes (all aria-hidden), staggers list reveals, ticks the price in, eases the FAQ,
   tilts cards, and throws confetti when a main CTA is clicked (the link still works as before).
   prefers-reduced-motion: the mascots are drawn in a still pose and nothing moves. Loops pause off-screen and in hidden tabs. */
(function () {
  'use strict';
  var d = document, root = d.documentElement;
  var still = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  var hasIO = 'IntersectionObserver' in window;
  var motion = !still && hasIO;
  function all(sel, el) { return Array.prototype.slice.call((el || d).querySelectorAll(sel)); }
  if (motion) root.classList.add('igb-m');

  /* ---------- the mascot (one drawing, posed by CSS) ---------- */
  function bot(cls, box) {
    return '<svg class="igb-bot ' + (cls || '') + '"' + (box || '') + ' viewBox="0 0 120 150" aria-hidden="true" focusable="false">' +
      '<g class="b-all">' +
      '<rect class="b-leg" x="44" y="126" width="13" height="16" rx="6"/><rect class="b-leg" x="63" y="126" width="13" height="16" rx="6"/>' +
      '<rect class="b-torso" x="33" y="90" width="54" height="44" rx="18"/>' +
      '<rect class="b-belly" x="45" y="101" width="30" height="20" rx="10"/>' +
      '<path class="b-core" d="M60 116.5l-5-4.6a3.1 3.1 0 0 1 5-3.6 3.1 3.1 0 0 1 5 3.6z"/>' +
      '<g class="b-arm b-arm-l"><rect x="19" y="94" width="13" height="31" rx="6.5"/></g>' +
      '<g class="b-arm b-arm-r"><rect x="88" y="94" width="13" height="31" rx="6.5"/></g>' +
      '<g class="b-head">' +
      '<path class="b-stem" d="M60 27V14"/><circle class="b-ant" cx="60" cy="10" r="6"/>' +
      '<rect class="b-ear" x="10" y="48" width="11" height="25" rx="5.5"/><rect class="b-ear" x="99" y="48" width="11" height="25" rx="5.5"/>' +
      '<rect class="b-skull" x="16" y="22" width="88" height="72" rx="30"/>' +
      '<rect class="b-shine" x="30" y="28" width="22" height="6" rx="3"/>' +
      '<rect class="b-screen" x="26" y="37" width="68" height="47" rx="18"/>' +
      '<g class="b-look"><g class="b-eyes"><ellipse cx="47" cy="57" rx="5.6" ry="7.2"/><ellipse cx="73" cy="57" rx="5.6" ry="7.2"/></g>' +
      '<path class="b-happy" d="M41 59.5q6-7.5 12 0M67 59.5q6-7.5 12 0"/>' +
      '<path class="b-mouth" d="M52.5 69.5q7.5 6.5 15 0"/></g>' +
      '<circle class="b-cheek" cx="36" cy="71" r="3.6"/><circle class="b-cheek" cx="84" cy="71" r="3.6"/>' +
      '</g></g></svg>';
  }
  var HEART = 'M12 20.3 4.6 13a4.6 4.6 0 0 1 6.5-6.5l.9.9.9-.9a4.6 4.6 0 0 1 6.5 6.5z';
  var SPARK = 'M12 2.5c.6 4.6 2.9 6.9 7.5 7.5-4.6.6-6.9 2.9-7.5 7.5-.6-4.6-2.9-6.9-7.5-7.5 4.6-.6 6.9-2.9 7.5-7.5z';

  /* Hero: the helper peeks out from behind the chat and waves; an Instagram badge sends up hearts and bubbles. */
  all('.igb-peek').forEach(function (el) { el.innerHTML = bot('pose-wave'); });
  all('.igb-emit').forEach(function (el) {
    var parts = ['h', 'b', 's', 'h', 'b', 'h', 's'], h = '<span class="igb-badge"><svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle class="dot" cx="16.9" cy="7.1" r="1"/></svg></span>';
    parts.forEach(function (p, i) {
      var g = p === 'h' ? '<svg viewBox="0 0 24 24"><path d="' + HEART + '"/></svg>'
        : p === 's' ? '<svg viewBox="0 0 24 24"><path d="' + SPARK + '"/></svg>'
        : '<svg viewBox="0 0 28 24"><path d="M4 3h20a3 3 0 0 1 3 3v9a3 3 0 0 1-3 3H11l-5 4v-4H4a3 3 0 0 1-3-3V6a3 3 0 0 1 3-3z"/><circle cx="9" cy="10.5" r="1.6"/><circle cx="14" cy="10.5" r="1.6"/><circle cx="19" cy="10.5" r="1.6"/></svg>';
      h += '<i class="igb-p igb-p' + i + ' t-' + p + '">' + g + '</i>';
    });
    el.innerHTML = h;
  });

  var EN = (root.lang || '').toLowerCase().indexOf('en') === 0;
  function svg(vb, inner) { return '<svg viewBox="' + vb + '" aria-hidden="true" focusable="false">' + inner + '</svg>'; }
  function heart(x, y, s, cls) { return '<path class="' + (cls || '') + '" transform="translate(' + x + ' ' + y + ') scale(' + s + ')" d="' + HEART + '"/>'; }
  function star(x, y, s, i) { return '<g transform="translate(' + x + ' ' + y + ') scale(' + s + ')"><path class="st st' + i + '" d="M0-9c.5 5.5 3.5 8.5 9 9-5.5.5-8.5 3.5-9 9-.5-5.5-3.5-8.5-9-9 5.5-.5 8.5-3.5 9-9z"/></g>'; }
  function person(x, y, cls) { return '<g class="s-person ' + (cls || '') + '"><circle cx="' + x + '" cy="' + y + '" r="13"/><path d="M' + (x - 25) + ' ' + (y + 54) + 'c0-22 10-35 25-35s25 13 25 35z"/></g>'; }
  function env(cls) { return '<g class="s-card ' + (cls || '') + '"><rect x="0" y="0" width="30" height="21" rx="4"/><path d="M1.5 3 15 12.5 28.5 3"/><circle cx="15" cy="13.5" r="2.8" class="seal"/></g>'; }
  function okb(x, y, cls) { return '<g class="s-ok ' + (cls || '') + '"><circle cx="' + x + '" cy="' + y + '" r="9"/><path d="M' + (x - 4) + ' ' + y + 'l3 3 5-5.5"/></g>'; }
  var ck = function (x, y) { return '<path class="ck" d="M' + x + ' ' + y + 'l3.5 3.5 7-7"/>'; };
  var MOONMASK = 0;
  function moon(x, y, r) {
    var id = 'igb-moon' + (++MOONMASK);
    return '<defs><mask id="' + id + '"><rect x="' + (x - r - 2) + '" y="' + (y - r - 2) + '" width="' + (2 * r + 4) + '" height="' + (2 * r + 4) + '" fill="#fff"/><circle cx="' + (x + r * .55) + '" cy="' + (y - r * .45) + '" r="' + r * .9 + '" fill="#000"/></mask></defs><circle class="moon" cx="' + x + '" cy="' + y + '" r="' + r + '" mask="url(#' + id + ')"/>';
  }

  /* "What the AI does": one small scene per card */
  var VIG = {
    1: function () { /* night: the helper answers under the moon */
      return svg('0 0 240 130', star(30, 28, .6, 0) + star(206, 18, .5, 1) + star(160, 40, .4, 2) + star(96, 14, .45, 3) + moon(196, 34, 15) +
        '<ellipse class="s-shadow" cx="60" cy="124" rx="30" ry="4"/>' + bot('pose-night', ' x="20" y="26" width="80" height="100"') +
        '<g class="dm dm1"><rect x="106" y="54" width="50" height="20" rx="10" class="q"/>' + heart(113, 57.5, .5, 'hq') + '<rect x="132" y="62" width="16" height="4" rx="2" class="lq"/></g>' +
        '<g class="dm dm2"><rect x="112" y="82" width="56" height="20" rx="10" class="a"/>' + ck(121, 92) + '<rect x="137" y="90" width="22" height="4" rx="2" class="la"/></g>');
    },
    2: function () { /* LINE, Facebook and Instagram feed one Q&A card */
      var ic = function (y, cls) { return '<g class="ch ' + cls + '"><rect x="18" y="' + (y - 14) + '" width="28" height="28" rx="' + (cls === 'fb' ? 14 : 8) + '"/></g>'; };
      return svg('0 0 240 130', '<defs><linearGradient id="igb-g2" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#feda75"/><stop offset=".35" stop-color="#fa7e1e"/><stop offset=".65" stop-color="#d62976"/><stop offset="1" stop-color="#4f5bd5"/></linearGradient></defs>' +
        '<path class="wire" d="M46 28C96 28 96 65 140 65M46 65H140M46 102C96 102 96 65 140 65"/>' +
        '<path class="pulse p1" pathLength="100" d="M46 28C96 28 96 65 140 65"/><path class="pulse p2" pathLength="100" d="M46 65H140"/><path class="pulse p3" pathLength="100" d="M46 102C96 102 96 65 140 65"/>' +
        ic(28, 'line') + ic(65, 'fb') + ic(102, 'ig') +
        '<path class="gl" d="M26 22.5h12a3 3 0 0 1 3 3v5a3 3 0 0 1-3 3h-6l-4 3v-3h-2a3 3 0 0 1-3-3v-5a3 3 0 0 1 3-3z"/>' +
        '<path class="gl" d="M33.5 76v-8h2.6l.4-3h-3v-2c0-.9.3-1.4 1.4-1.4h1.6v-2.7c-.3 0-1.2-.1-2.3-.1-2.2 0-3.7 1.3-3.7 3.8v2.4h-2.5v3h2.5v8z"/>' +
        '<rect class="glo" x="24" y="94" width="16" height="16" rx="5"/><circle class="glo" cx="32" cy="102" r="3.6"/>' +
        '<g class="qa"><rect x="140" y="30" width="84" height="72" rx="10"/><rect class="r" x="150" y="44" width="64" height="9" rx="4.5"/><rect class="r hot" x="150" y="60" width="64" height="9" rx="4.5"/><rect class="r" x="150" y="76" width="44" height="9" rx="4.5"/></g>');
    },
    3: function () { /* hand-off: the helper passes the chat to a person, with an email ping */
      return svg('0 0 240 130', '<ellipse class="s-shadow" cx="54" cy="124" rx="30" ry="4"/><ellipse class="s-shadow" cx="196" cy="124" rx="26" ry="4"/>' +
        bot('pose-phone', ' x="14" y="26" width="80" height="100"') + '<g class="bub"><rect x="86" y="40" width="40" height="22" rx="11"/><circle cx="98" cy="51" r="2.2"/><circle cx="106" cy="51" r="2.2"/><circle cx="114" cy="51" r="2.2"/></g>' +
        env('hand') + person(196, 74) + okb(216, 56, 'mail'));
    },
    4: function () { /* you reply, the helper pauses */
      return svg('0 0 240 130', '<ellipse class="s-shadow" cx="52" cy="124" rx="26" ry="4"/><ellipse class="s-shadow" cx="182" cy="124" rx="30" ry="4"/>' +
        person(52, 72, 'me') + '<g class="typing"><rect x="70" y="30" width="44" height="22" rx="11"/><circle cx="83" cy="41" r="2.4"/><circle cx="92" cy="41" r="2.4"/><circle cx="101" cy="41" r="2.4"/></g>' +
        bot('pose-quiet', ' x="142" y="26" width="80" height="100"') +
        '<g class="pause"><circle cx="210" cy="30" r="12"/><rect x="205" y="24" width="3.5" height="12" rx="1.5"/><rect x="211.5" y="24" width="3.5" height="12" rx="1.5"/></g>');
    },
    5: function () { /* a long answer goes out as several messages */
      return svg('0 0 240 130', '<g class="long"><rect x="30" y="20" width="180" height="40" rx="12"/><rect class="l" x="42" y="30" width="150" height="5" rx="2.5"/><rect class="l" x="42" y="40" width="156" height="5" rx="2.5"/><rect class="l" x="42" y="50" width="110" height="5" rx="2.5"/></g>' +
        '<g class="pc pc1"><rect x="30" y="14" width="120" height="26" rx="13"/><rect class="l" x="42" y="24.5" width="90" height="5" rx="2.5"/><text x="150" y="31" class="n">1</text></g>' +
        '<g class="pc pc2"><rect x="30" y="50" width="140" height="26" rx="13"/><rect class="l" x="42" y="60.5" width="110" height="5" rx="2.5"/><text x="170" y="67" class="n">2</text></g>' +
        '<g class="pc pc3"><rect x="30" y="86" width="100" height="26" rx="13"/><rect class="l" x="42" y="96.5" width="70" height="5" rx="2.5"/><text x="130" y="103" class="n">3</text></g>' +
        bot('pose-wave', ' x="176" y="58" width="56" height="70"'));
    },
    6: function () { /* privacy note with a lock */
      return svg('0 0 240 130', '<g class="note"><rect x="34" y="22" width="112" height="86" rx="12"/><rect class="l" x="48" y="40" width="70" height="6" rx="3"/><rect class="l" x="48" y="54" width="84" height="5" rx="2.5"/><rect class="l" x="48" y="66" width="76" height="5" rx="2.5"/><rect class="l" x="48" y="78" width="56" height="5" rx="2.5"/></g>' +
        '<g class="lock"><path class="sh" d="M150 74v-10a14 14 0 0 1 28 0v10"/><rect x="142" y="72" width="44" height="36" rx="9"/><circle class="kh" cx="164" cy="88" r="4"/><rect class="kh" x="162.2" y="89" width="3.6" height="9" rx="1.8"/></g>' +
        '<circle class="ring" cx="164" cy="88" r="30"/>' + bot('pose-sit', ' x="188" y="64" width="48" height="60"'));
    }
  };
  all('.igb-fc').forEach(function (li) {
    var n = (li.className.match(/fc-(\d)/) || [])[1], v = li.querySelector('.igb-vig');
    if (v && VIG[n]) v.innerHTML = VIG[n]();
  });

  /* Setup: the three things, checked off one by one */
  all('.igb-setup').forEach(function (el) {
    var rows = EN ? ['Professional account', 'Linked to your Facebook Page', 'Allow access to messages'] : ['專業帳號', '連結 Facebook 粉專', '允許存取訊息'];
    var ics = ['<span class="ic ig"></span>', '<span class="ic fb">f</span>', '<span class="ic msg"></span>'];
    var h = '<div class="igb-set-card">';
    rows.forEach(function (r, i) { h += '<div class="row r' + (i + 1) + '">' + ics[i] + '<span class="t">' + r + '</span>' + (i < 2 ? '<span class="ok"></span>' : '<span class="igb-tg"><i></i></span>') + '</div>'; });
    el.innerHTML = h + '</div><span class="igb-setup-bot">' + bot('pose-wave') + '</span>';
  });

  /* 24-hour rule: the AI answers at the start, the window runs out, then a person replies in the app */
  all('.igb-s-clock').forEach(function (el) {
    var ticks = '';
    for (var i = 0; i < 12; i++) ticks += '<path class="tk" transform="rotate(' + i * 30 + ' 92 104)" d="M92 46v6"/>';
    el.innerHTML = svg('0 0 340 220',
      '<circle class="ring0" cx="92" cy="104" r="64"/><circle class="arc" cx="92" cy="104" r="64" pathLength="100" transform="rotate(-90 92 104)"/>' +
      '<circle class="ringx" cx="92" cy="104" r="64"/>' + ticks +
      '<g class="hand"><path d="M92 104V60"/><circle cx="92" cy="104" r="4"/></g>' +
      '<text class="big" x="92" y="140">24</text><text class="unit" x="92" y="156">' + (EN ? 'hours' : '小時') + '</text>' +
      '<g class="dm dm1"><rect x="112" y="14" width="46" height="20" rx="10" class="q"/>' + heart(118, 17.5, .5, 'hq') + '<rect x="134" y="22" width="16" height="4" rx="2" class="lq"/></g>' +
      '<g class="dm dm2"><rect x="120" y="40" width="54" height="20" rx="10" class="a"/>' + ck(129, 50) + '<rect x="145" y="48" width="20" height="4" rx="2" class="la"/></g>' +
      '<text class="late" x="92" y="204">' + (EN ? 'Reply in the Instagram app' : '請在 Instagram App 裡回覆') + '</text>' +
      '<ellipse class="s-shadow" cx="232" cy="200" rx="34" ry="5"/>' + bot('pose-phone', ' x="190" y="96" width="84" height="105"') +
      env('hand') + person(312, 148) + okb(330, 128, 'mail'));
  });

  /* How to start: the helper ticks the five steps off a list */
  all('.igb-s-list').forEach(function (el) {
    var rows = '';
    for (var i = 0; i < 5; i++) rows += '<g class="it it' + i + '"><rect class="bx" x="118" y="' + (40 + i * 24) + '" width="14" height="14" rx="4"/><path class="ck" d="M121 ' + (47 + i * 24) + 'l3 3 5.5-6"/><rect class="l" x="140" y="' + (44 + i * 24) + '" width="' + [72, 88, 96, 66, 80][i] + '" height="6" rx="3"/></g>';
    el.innerHTML = svg('0 0 260 180', '<ellipse class="s-shadow" cx="56" cy="170" rx="34" ry="5"/>' + bot('pose-point', ' x="6" y="46" width="100" height="125"') +
      '<g class="clip"><rect x="104" y="20" width="136" height="150" rx="14"/><rect class="clp" x="150" y="12" width="44" height="16" rx="6"/></g>' + rows);
  });

  /* Price: Instagram and Facebook in one plan */
  all('.igb-plan-art').forEach(function (el) {
    el.innerHTML = svg('0 0 300 220', '<defs><linearGradient id="igb-g3" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#feda75"/><stop offset=".35" stop-color="#fa7e1e"/><stop offset=".65" stop-color="#d62976"/><stop offset="1" stop-color="#4f5bd5"/></linearGradient></defs>' +
      star(40, 40, .7, 0) + star(260, 30, .6, 1) + star(250, 150, .5, 2) + star(30, 170, .5, 3) +
      '<g class="tk ig"><rect x="70" y="40" width="56" height="56" rx="16" fill="url(#igb-g3)"/><rect class="glo" x="84" y="54" width="28" height="28" rx="9"/><circle class="glo" cx="98" cy="68" r="6.5"/></g>' +
      '<g class="tk fb"><circle cx="202" cy="68" r="28"/><path class="glf" d="M205.5 90v-17h5.6l.8-6.4h-6.4v-4.1c0-1.9.6-3.1 3.2-3.1h3.4v-5.8c-.6 0-2.6-.2-5-.2-4.9 0-8.3 3-8.3 8.5v4.7h-5.6V73h5.6v17z"/></g>' +
      '<path class="plus" d="M150 62v12M144 68h12"/>' +
      '<g class="one"><rect x="96" y="118" width="108" height="56" rx="14"/>' + '<circle class="c" cx="124" cy="146" r="12"/><path class="ckw" d="M118.5 146l4 4 7-7.5"/><rect class="l" x="144" y="138" width="46" height="6" rx="3"/><rect class="l" x="144" y="150" width="32" height="6" rx="3"/></g>' +
      bot('pose-cheer', ' x="214" y="112" width="72" height="90"'));
  });

  /* FAQ: a question mark turns into a lightbulb moment */
  all('.igb-s-faq').forEach(function (el) {
    el.innerHTML = svg('0 0 220 150', '<ellipse class="s-shadow" cx="62" cy="144" rx="32" ry="5"/>' + bot('pose-think', ' x="12" y="22" width="100" height="125"') +
      '<g class="qb"><path d="M120 22h66a14 14 0 0 1 14 14v26a14 14 0 0 1-14 14h-50l-14 12v-12h-2a14 14 0 0 1-14-14V36a14 14 0 0 1 14-14z"/><text class="q" x="153" y="61">?</text><text class="x" x="153" y="61">!</text></g>');
  });

  /* Contact: the helper holds up your message */
  all('.igb-s-mail').forEach(function (el) {
    el.innerHTML = svg('0 0 240 150', '<ellipse class="s-shadow" cx="70" cy="144" rx="34" ry="5"/>' + bot('pose-phone', ' x="18" y="20" width="100" height="125"') +
      '<g class="s-card big"><rect x="120" y="58" width="70" height="48" rx="8"/><path d="M122 62 155 86 188 62"/><circle cx="155" cy="88" r="6" class="seal"/></g>' +
      '<g class="fly"><path d="M196 46l22-10-8 22-4-8z"/></g>');
  });

  /* Rule cards get a small icon each; setup steps get a number badge */
  var RIC = ['<path d="M13.5 2 4 13.5h6L9 22l10-12h-6.2z"/>', '<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M10 18.5h4"/>', '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3.5 7 12 13l8.5-6"/>'];
  all('#rule .igb-cards > li').forEach(function (li, i) {
    var s = d.createElement('span'); s.className = 'igb-ric r' + i; s.setAttribute('aria-hidden', 'true');
    s.innerHTML = '<svg viewBox="0 0 24 24">' + (RIC[i] || RIC[0]) + '</svg>';
    li.insertBefore(s, li.firstChild);
  });
  var WIC = ['<rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M9 8h6M9 12h6M9 16h3"/>', '<rect x="3" y="4" width="18" height="13" rx="2.5"/><path d="M8 21h8M7 13l3-3 3 2 4-4"/>', '<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/>', '<path d="M12 5v14M5 12h14"/>'];
  all('#why .why-list > li').forEach(function (li, i) {
    li.parentNode.classList.add('igb-wcards');
    var s = d.createElement('span'); s.className = 'igb-ric'; s.setAttribute('aria-hidden', 'true');
    s.innerHTML = '<svg viewBox="0 0 24 24">' + (WIC[i] || WIC[0]) + '</svg>';
    li.insertBefore(s, li.firstChild);
  });
  all('#setup .why-list > li > b').forEach(function (b) {
    var tn = b.firstChild, m = tn && tn.nodeType === 3 && tn.nodeValue.match(/^(\d)\.\s*/);
    if (!m) return;
    tn.nodeValue = tn.nodeValue.slice(m[0].length);
    var n = d.createElement('span'); n.className = 'igb-n'; n.textContent = m[1] + '.';
    b.insertBefore(n, tn);
  });
  /* tap on touch screens replays a card's little jump */
  all('.igb-fc').forEach(function (li) {
    li.addEventListener('click', function () { li.classList.remove('igb-tap'); void li.offsetWidth; li.classList.add('igb-tap'); });
  });
  /* Final CTA: the helper sits on the box and cheers when a button is hovered or pressed. */
  all('.igb-cta-bot').forEach(function (el) {
    el.innerHTML = bot('pose-sit');
    var box = el.parentNode.querySelector('.cta-box');
    if (!box || !motion) return;
    all('.pill', box).forEach(function (p) {
      p.addEventListener('mouseenter', function () { el.classList.add('cheer'); });
      p.addEventListener('mouseleave', function () { el.classList.remove('cheer'); });
      p.addEventListener('focus', function () { el.classList.add('cheer'); });
      p.addEventListener('blur', function () { el.classList.remove('cheer'); });
    });
  });

  if (!motion) {
    all('.igb-stag').forEach(function (el) { el.classList.add('igb-in'); });
    return;
  }

  /* ---------- loops run only while on screen and while the tab is visible ---------- */
  var loopIO = new IntersectionObserver(function (es) {
    es.forEach(function (en) { en.target.classList.toggle('igb-run', en.isIntersecting); });
  }, { rootMargin: '60px 0px' });
  all('.igb-loop').forEach(function (el) { loopIO.observe(el); });
  d.addEventListener('visibilitychange', function () { root.classList.toggle('igb-hid', d.hidden); });

  /* ---------- staggered reveals ---------- */
  var lists = all('#items .igb-feats, #setup .why-list, #rule .why-list, #why .why-list, .la-plan ul, .igb-hub .igb-chs');
  lists.forEach(function (ul) {
    ul.classList.add('igb-stag');
    all(':scope > *', ul).forEach(function (li, i) { li.style.setProperty('--i', i); });
  });
  var revIO = new IntersectionObserver(function (es) {
    es.forEach(function (en) {
      if (!en.isIntersecting) return;
      en.target.classList.add('igb-in');
      revIO.unobserve(en.target);
      if (en.target.igbOnce) en.target.igbOnce();
    });
  }, { rootMargin: '0px 0px -12% 0px' });
  lists.forEach(function (ul) { revIO.observe(ul); });

  /* Setup checklist plays once when it scrolls in; hovering it plays it again. */
  all('.igb-setup').forEach(function (el) {
    var o = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { o.disconnect(); el.classList.add('go'); } }, { threshold: 0.5 });
    o.observe(el);
    el.parentNode.addEventListener('mouseenter', function () { if (!el.classList.contains('go')) return; el.classList.remove('go'); void el.offsetWidth; el.classList.add('go'); });
  });

  /* ---------- price and numbers tick in ---------- */
  function odometer(b) {
    var txt = b.textContent, m = txt.match(/^(\D*)([\d,]+)(.*)$/);
    if (!m || b.getAttribute('data-igb')) return null;
    b.setAttribute('data-igb', '1');
    var cols = [], h = '<span class="igb-vh">' + txt + '</span><span class="igb-odo" aria-hidden="true">' + m[1];
    m[2].split('').forEach(function (c) {
      if (c === ',') { h += ','; return; }
      var st = ''; for (var k = 0; k <= 9; k++) st += '<span>' + k + '</span>';
      h += '<span class="igb-dg"><span class="igb-st" data-n="' + c + '">' + st + '</span></span>';
    });
    b.innerHTML = h + m[3] + '</span>';
    return function () {
      all('.igb-st', b).forEach(function (s, i) {
        s.style.transitionDelay = (i * 0.12) + 's';
        s.style.transform = 'translateY(' + (-s.getAttribute('data-n') * 10) + '%)';
      });
    };
  }
  function countUp(el, n) {
    var t0 = 0, w = String(n).length;
    el.style.minWidth = w + 'ch';
    requestAnimationFrame(function step(ts) {
      if (!t0) t0 = ts;
      var k = Math.min(1, (ts - t0) / 1100);
      el.textContent = Math.round(n * (1 - Math.pow(1 - k, 3)));
      if (k < 1) requestAnimationFrame(step);
    });
  }
  all('.la-plan').forEach(function (plan) {
    var ul = plan.querySelector('ul');
    var go = function () {
      var b = plan.querySelector('.la-price b'), run = b && odometer(b);
      if (run) requestAnimationFrame(function () { requestAnimationFrame(run); });
      plan.classList.add('igb-priced');
      all('li b', plan).forEach(function (lb) {
        var tn = lb.firstChild;
        if (!tn || tn.nodeType !== 3) return;
        var mm = tn.nodeValue.match(/^(\D*?)(\d{2,4})(\D.*)?$/);
        if (!mm) return;
        var span = d.createElement('span'); span.className = 'igb-num'; span.textContent = mm[2];
        lb.insertBefore(d.createTextNode(mm[1]), tn);
        lb.insertBefore(span, tn);
        tn.nodeValue = mm[3] || '';
        span.textContent = '0';
        setTimeout(function () { countUp(span, +mm[2]); }, 350);
      });
    };
    var o = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { o.disconnect(); go(); } }, { threshold: 0.35 });
    o.observe(ul || plan);
  });

  /* ---------- FAQ: open and close with an eased height ---------- */
  all('.faq details').forEach(function (det) {
    var sum = det.querySelector('summary'), anim = null;
    if (!sum || !det.animate) return;
    sum.addEventListener('click', function (e) {
      e.preventDefault();
      if (anim) anim.cancel();
      var from = det.offsetHeight;
      det.style.overflow = 'hidden';
      var closing = det.open, to;
      if (closing) to = sum.offsetHeight;
      else { det.open = true; to = det.offsetHeight; }
      anim = det.animate({ height: [from + 'px', to + 'px'] }, { duration: closing ? 260 : 380, easing: 'cubic-bezier(.22, 1, .36, 1)' });
      anim.onfinish = function () { if (closing) det.open = false; det.style.overflow = ''; anim = null; };
      anim.oncancel = function () { det.style.overflow = ''; };
    });
  });

  /* ---------- card tilt (mouse only) ---------- */
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
    all('.la-plan, .igb-ch, .igb-hub .fb-src').forEach(function (c) {
      var raf = 0;
      c.classList.add('igb-tilt');
      c.addEventListener('pointermove', function (e) {
        var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        var amt = c.classList.contains('la-plan') ? 4 : 8;
        cancelAnimationFrame(raf);
        raf = requestAnimationFrame(function () {
          c.style.transform = 'perspective(900px) rotateX(' + (-y * amt).toFixed(2) + 'deg) rotateY(' + (x * amt).toFixed(2) + 'deg) translateY(-3px)';
          c.style.setProperty('--gx', ((x + 0.5) * 100).toFixed(1) + '%');
          c.style.setProperty('--gy', ((y + 0.5) * 100).toFixed(1) + '%');
        });
      });
      c.addEventListener('pointerleave', function () { cancelAnimationFrame(raf); c.style.transform = ''; });
    });
  }

  /* ---------- confetti on the main CTAs (never blocks the click) ---------- */
  var COLORS = ['#d9622b', '#f08a55', '#ffb547', '#e1306c', '#c13584', '#833ab4', '#5851db', '#f3efe9'];
  function burst(x, y) {
    var layer = d.createElement('div');
    layer.className = 'igb-confetti';
    layer.setAttribute('aria-hidden', 'true');
    d.body.appendChild(layer);
    var n = 30, done = 0;
    for (var i = 0; i < n; i++) {
      var p = d.createElement('i'), a = (-90 + (Math.random() - 0.5) * 150) * Math.PI / 180, v = 90 + Math.random() * 130;
      var dx = Math.cos(a) * v, dy = Math.sin(a) * v, rot = (Math.random() - 0.5) * 720;
      p.style.left = x + 'px'; p.style.top = y + 'px';
      p.style.background = COLORS[i % COLORS.length];
      if (i % 3 === 0) p.className = 'r';
      if (i % 5 === 0) p.className = 'h';
      layer.appendChild(p);
      p.animate([
        { transform: 'translate(-50%, -50%) rotate(0deg) scale(.6)', opacity: 1 },
        { transform: 'translate(calc(-50% + ' + dx + 'px), calc(-50% + ' + dy + 'px)) rotate(' + rot / 2 + 'deg) scale(1)', opacity: 1, offset: 0.45 },
        { transform: 'translate(calc(-50% + ' + dx * 1.25 + 'px), calc(-50% + ' + (dy + 140) + 'px)) rotate(' + rot + 'deg) scale(.9)', opacity: 0 }
      ], { duration: 1100 + Math.random() * 500, easing: 'cubic-bezier(.2, .7, .4, 1)' }).onfinish = function () { if (++done === n) layer.remove(); };
    }
  }
  all('.hero .btns .pill:not(.ghost), .la-buy .pill, .cta-box .pill:not(.cta-ghost)').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      var r = btn.getBoundingClientRect();
      burst(e.clientX || r.left + r.width / 2, e.clientY || r.top + r.height / 2);
      all('.igb-cta-bot').forEach(function (b) { b.classList.remove('jump'); void b.offsetWidth; b.classList.add('jump'); });
    });
  });
})();

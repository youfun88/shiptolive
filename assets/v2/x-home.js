/* Home page only: sections fade up as they scroll into view.
   Only blocks still below the screen when this runs are hidden first, so nothing already visible flashes,
   and without JS (or with reduced motion) every block is simply there. */
(function () {
  var els = [].slice.call(document.querySelectorAll('.hm-rv'));
  if (!els.length || !('IntersectionObserver' in window)) return;
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  function done(el) { el.classList.remove('hm-pre', 'hm-in'); el.style.removeProperty('--hm-d'); }
  var io = new IntersectionObserver(function (entries) {
    var n = 0;
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      var el = en.target, d = Math.min(n++, 4) * 70;
      io.unobserve(el);
      el.style.setProperty('--hm-d', d + 'ms');
      el.classList.add('hm-in');
      setTimeout(function () { done(el); }, d + 700); // hand hover transitions back to the element
    });
  }, { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });
  var vh = window.innerHeight || document.documentElement.clientHeight;
  els.forEach(function (el) {
    if (el.getBoundingClientRect().top > vh * 0.94) { el.classList.add('hm-pre'); io.observe(el); }
  });
})();

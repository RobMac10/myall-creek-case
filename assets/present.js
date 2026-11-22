/* Presenter view: one step per screen. Arrow keys, space, Page Up/Down, swipe; F for full screen. */
(function () {
  'use strict';
  var slides = Array.prototype.slice.call(document.querySelectorAll('.slide'));
  var num = document.getElementById('pnum');
  var i = 0;
  function show(n) {
    i = Math.max(0, Math.min(slides.length - 1, n));
    slides.forEach(function (s, k) { s.classList.toggle('on', k === i); });
    if (num) num.textContent = String(i + 1);
    if (history.replaceState) history.replaceState(null, '', '#' + (i + 1));
    var deck = document.getElementById('deck'); if (deck) deck.scrollTop = 0;
  }
  function next() { show(i + 1); }
  function prev() { show(i - 1); }
  document.getElementById('next').addEventListener('click', next);
  document.getElementById('prev').addEventListener('click', prev);
  document.addEventListener('keydown', function (e) {
    var t = e.target && e.target.tagName;
    if (t === 'INPUT' || t === 'TEXTAREA') return;
    if (document.getElementById('pt-lightbox')) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { e.preventDefault(); next(); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); prev(); }
    else if (e.key === 'Home') show(0);
    else if (e.key === 'End') show(slides.length - 1);
    else if (e.key === 'f' || e.key === 'F') toggleFs();
    else if (e.key === 's' || e.key === 'S') { var b = slides[i].querySelector('.reveal-btn'); if (b) b.click(); }
  });
  function toggleFs() {
    var d = document;
    if (!d.fullscreenElement) { if (d.documentElement.requestFullscreen) d.documentElement.requestFullscreen(); }
    else if (d.exitFullscreen) d.exitFullscreen();
  }
  document.getElementById('fs').addEventListener('click', toggleFs);
  Array.prototype.forEach.call(document.querySelectorAll('.reveal-btn'), function (b) {
    b.addEventListener('click', function () {
      var r = b.nextElementSibling;
      var open = r.hasAttribute('hidden');
      if (open) r.removeAttribute('hidden'); else r.setAttribute('hidden', '');
      b.setAttribute('aria-expanded', String(open));
      b.textContent = open ? 'Hide the source' : 'Show the source';
    });
  });
  var x0 = null;
  document.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  document.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (e.target.closest && e.target.closest('input,.pt-ctl,.reveal')) return;
    if (Math.abs(dx) > 60) { if (dx < 0) next(); else prev(); }
  }, { passive: true });
  function fromHash() {
    var h = parseInt((location.hash || '').replace('#', ''), 10);
    if (isNaN(h)) h = 1;
    if (h - 1 !== i || !slides[i].classList.contains('on')) show(h - 1);
  }
  window.addEventListener('hashchange', fromHash);
  fromHash();
})();

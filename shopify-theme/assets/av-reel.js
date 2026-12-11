/* ARVERNA reel: stories-style hero.
   Tap right = next, tap left = last, hold = pause, swipe = move, double tap = save the piece.
   Only the clip on screen and the next one load. Each clip plays up to CAP seconds. */
(function () {
  'use strict';
  var d = document, w = window;
  var reduce = !!(w.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  var CAP = 9, IMG = 6;
  var FULL = ['0110110', '1111111', '1111111', '0111110', '0011100', '0001000'];
  function heartSvg() {
    var s = '<svg viewBox="0 0 7 6" aria-hidden="true" focusable="false">', x, y;
    for (y = 0; y < 6; y++) for (x = 0; x < 7; x++) if (FULL[y].charAt(x) === '1') s += '<rect x="' + (x + 0.06) + '" y="' + (y + 0.06) + '" width=".88" height=".88"/>';
    return s + '</svg>';
  }

  function init(root) {
    if (root.__avReel) return;
    root.__avReel = true;
    var clips = [].slice.call(root.querySelectorAll('.av-reel__clip')), n = clips.length;
    if (!n) return;
    var bars = [].slice.call(root.querySelectorAll('.av-reel__bars b'));
    var num = root.querySelector('[data-n]'), playB = root.querySelector('[data-play]'), soundB = root.querySelector('[data-sound]');
    var cur = 0, paused = reduce, muted = true, held = false, inView = true, raf = 0, last = 0, el = 0;

    function vid(i) { var c = clips[(i + n) % n]; return c ? c.querySelector('video') : null; }
    function load(i) {
      var v = vid(i);
      if (!v || v.getAttribute('src') || !v.getAttribute('data-src')) return;
      /* phones that play HLS get the adaptive stream: the right size for the screen and the connection */
      var hls = v.getAttribute('data-hls');
      v.preload = 'auto';
      v.src = hls && v.canPlayType('application/vnd.apple.mpegurl') ? hls : v.getAttribute('data-src');
    }
    function live() { return !paused && !held && inView && !d.hidden; }
    function dur() { var v = vid(cur); return v && v.duration && isFinite(v.duration) ? Math.min(v.duration, CAP) : IMG; }
    function pos() { var v = vid(cur); return v ? (v.currentTime || 0) : el; }

    function paint() {
      clips.forEach(function (c, i) {
        var k = (i - cur + n) % n;
        c.classList.toggle('is-on', k === 0);
        c.classList.toggle('is-next', n > 1 && k === 1);
        c.classList.toggle('is-prev', n > 2 && k === n - 1);
        c.classList.toggle('is-next2', n > 4 && k === 2);
        c.classList.toggle('is-prev2', n > 4 && k === n - 2);
        if (k === 0) c.removeAttribute('aria-hidden'); else c.setAttribute('aria-hidden', 'true');
        var a = c.querySelector('.av-reel__go');
        if (a) { if (k === 0) a.removeAttribute('tabindex'); else a.setAttribute('tabindex', '-1'); }
      });
      bars.forEach(function (b, i) { b.style.setProperty('--p', i < cur ? 1 : 0); });
      if (num) num.textContent = (cur < 9 ? '0' : '') + (cur + 1);
    }

    function run() {
      var v = vid(cur);
      if (v) {
        if (live()) {
          var p = v.play();
          if (p && p.catch) p.catch(function () { if (!v.muted) { v.muted = muted = true; syncSound(); run(); } else setPaused(true); });
        } else v.pause();
      }
      cancelAnimationFrame(raf);
      last = performance.now();
      raf = requestAnimationFrame(tick);
    }
    function tick(now) {
      var dt = Math.min((now - last) / 1000, 0.1), on = live();
      last = now;
      if (!vid(cur) && on) el += dt;
      var D = dur(), P = Math.min(pos() / D, 1);
      if (bars[cur]) bars[cur].style.setProperty('--p', P);
      if (on && P >= 1 && n > 1) { go(cur + 1); return; }
      if (on && P >= 1) { var v = vid(cur); if (v) { try { v.currentTime = 0; } catch (e) {} } el = 0; }
      raf = on ? requestAnimationFrame(tick) : 0;
    }

    function go(i) {
      var prev = cur, pv = vid(prev);
      cur = (i % n + n) % n;
      if (pv && prev !== cur) pv.pause();
      paint();
      if (!reduce && prev !== cur) {
        var c = clips[cur];
        c.classList.remove('is-in'); void c.offsetWidth; c.classList.add('is-in');
        root.classList.remove('is-cutting'); void root.offsetWidth; root.classList.add('is-cutting');
      }
      load(cur); load(cur + 1);
      var v = vid(cur);
      if (v) { v.muted = muted; try { v.currentTime = 0; } catch (e) {} }
      el = 0;
      run();
    }

    function setPaused(p) {
      paused = p;
      if (playB) { playB.setAttribute('aria-pressed', p ? 'true' : 'false'); playB.textContent = p ? 'play' : 'pause'; }
      run();
    }
    function syncSound() {
      clips.forEach(function (c) { var v = c.querySelector('video'); if (v) v.muted = muted; });
      if (soundB) { soundB.setAttribute('aria-pressed', muted ? 'false' : 'true'); soundB.textContent = muted ? 'sound off' : 'sound on'; }
    }
    if (playB) playB.addEventListener('click', function () { setPaused(!paused); });
    if (soundB) soundB.addEventListener('click', function () { muted = !muted; syncSound(); if (!muted && paused) setPaused(false); else run(); });

    /* save the piece on screen */
    function love(x, y) {
      var r = root.getBoundingClientRect(), c = clips[cur], h = c.getAttribute('data-h');
      var e = d.createElement('span');
      e.className = 'av-reel__love';
      e.innerHTML = heartSvg();
      e.style.left = (x - r.left) + 'px';
      e.style.top = (y - r.top) + 'px';
      root.appendChild(e);
      setTimeout(function () { e.remove(); }, 1100);
      if (w.AVMotion && w.AVMotion.burst) w.AVMotion.burst(e);
      if (h && w.AVWish && w.AVWish.add) {
        w.AVWish.add({ h: h, id: c.getAttribute('data-id'), t: c.getAttribute('data-t'), img: c.getAttribute('data-img') || '', p: +c.getAttribute('data-p') || 0 }, 'reel');
        var nav = d.querySelector('.av-wish-nav__b'), img = c.getAttribute('data-img');
        if (nav && img && w.AVMotion && w.AVMotion.fly) w.AVMotion.fly(img, e.getBoundingClientRect(), nav);
      }
    }

    /* taps, holds, swipes */
    var holdT = 0, pend = 0, tapAt = 0, sx = 0, sy = 0, down = false;
    [].slice.call(root.querySelectorAll('.av-reel__tap')).forEach(function (b) {
      var dir = +b.getAttribute('data-dir') || 1;
      b.addEventListener('pointerdown', function (e) {
        if (e.button > 0) return;
        down = true; sx = e.clientX; sy = e.clientY;
        clearTimeout(holdT);
        holdT = setTimeout(function () { held = true; root.classList.add('is-held'); run(); }, 240);
      });
      b.addEventListener('pointerup', function (e) {
        if (!down) return;
        down = false;
        clearTimeout(holdT);
        if (held) { held = false; root.classList.remove('is-held'); run(); return; }
        var dx = e.clientX - sx, dy = e.clientY - sy;
        if (Math.abs(dx) > 42 && Math.abs(dx) > Math.abs(dy)) { clearTimeout(pend); pend = 0; go(cur + (dx < 0 ? 1 : -1)); return; }
        if (Math.abs(dy) > 12) return;
        var now = Date.now();
        if (pend && now - tapAt < 320) { clearTimeout(pend); pend = 0; love(e.clientX, e.clientY); return; }
        tapAt = now;
        pend = setTimeout(function () { pend = 0; go(cur + dir); }, 280);
      });
      b.addEventListener('pointercancel', function () { down = false; clearTimeout(holdT); if (held) { held = false; root.classList.remove('is-held'); run(); } });
      b.addEventListener('click', function (e) { if (e.detail === 0) go(cur + dir); });
      b.addEventListener('contextmenu', function (e) { e.preventDefault(); });
    });
    clips.forEach(function (c, i) {
      c.addEventListener('click', function () { if (c.classList.contains('is-prev') || c.classList.contains('is-next') || c.classList.contains('is-prev2') || c.classList.contains('is-next2')) go(i); });
      var v = c.querySelector('video');
      if (v) v.addEventListener('ended', function () { if (clips[cur] === c && live()) go(cur + 1); });
    });
    root.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(cur + 1); }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); go(cur - 1); }
    });

    /* play only while on screen */
    if ('IntersectionObserver' in w) {
      new IntersectionObserver(function (es) { inView = es[0].isIntersecting && es[0].intersectionRatio > 0.3; run(); }, { threshold: [0, 0.3, 0.6] }).observe(root);
    }
    d.addEventListener('visibilitychange', run);

    /* fit under the header */
    function fit() {
      var t = root.getBoundingClientRect().top + (w.scrollY || w.pageYOffset || 0);
      if (t > 0 && t < 260) root.style.setProperty('--av-hh', Math.round(t) + 'px');
    }
    fit();
    w.addEventListener('resize', fit);
    w.addEventListener('load', fit);

    paint();
    load(0); load(1);
    syncSound();
    setPaused(reduce);
    requestAnimationFrame(function () { root.classList.add('is-ready'); });
  }

  function boot() { [].slice.call(d.querySelectorAll('[data-av-reel]')).forEach(init); }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', boot); else boot();
  d.addEventListener('shopify:section:load', boot);
})();

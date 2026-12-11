/* ARVERNA brand layer. Plain JS, no dependencies. Every feature boots on its own so one failure cannot stop the others. */
(function () {
  'use strict';
  var d = document, html = d.documentElement;
  window.AV_READY = true;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  function $$(s, r) { return [].slice.call((r || d).querySelectorAll(s)); }
  function boot(sel, fn) {
    $$(sel).forEach(function (el) {
      if (el.__av) return;
      el.__av = 1;
      try { fn(el); } catch (e) { if (window.console) console.warn('[av]', sel, e); }
    });
  }

  /* reveal on scroll */
  var io = null;
  function reveal() {
    var els = $$('[data-av-in]:not(.is-in)');
    if (!('IntersectionObserver' in window) || reduce) { els.forEach(function (e) { e.classList.add('is-in'); }); return; }
    if (!io) {
      io = new IntersectionObserver(function (items) {
        items.forEach(function (it) { if (it.isIntersecting) { it.target.classList.add('is-in'); io.unobserve(it.target); } });
      }, { rootMargin: '0px 0px -8% 0px' });
    }
    els.forEach(function (e) { if (!e.__avIn) { e.__avIn = 1; io.observe(e); } });
  }

  /* hero: a strip of looks that moves one frame at a time */
  function hero(root) {
    var slides = $$('.av-hero__slide', root), panels = $$('.av-hero__panel', root), dots = $$('.av-hero__dot', root);
    var n = slides.length;
    if (n < 2) return;
    var single = root.classList.contains('av-hero--single');
    var mq = matchMedia('(min-width:900px)');
    var cur = 0, pos = [];
    var count = root.querySelector('[data-av-count]');
    function two(v) { return (v < 10 ? '0' : '') + v; }
    function vis() { return single ? 1 : (mq.matches ? 3 : 2); }
    function top() {
      var t = root.getBoundingClientRect().top + (window.pageYOffset || 0);
      if (t >= 0 && t < 280) root.style.setProperty('--av-top', Math.round(t) + 'px');
    }
    function put(i, x, jump) {
      var s = slides[i];
      if (jump) s.classList.add('is-jump');
      s.style.setProperty('--p', x); s.style.setProperty('--pd', x);
      pos[i] = x;
    }
    function settle() { void root.offsetWidth; slides.forEach(function (s) { s.classList.remove('is-jump'); }); }
    function mark() {
      var v = vis();
      slides.forEach(function (s, i) {
        s.classList.toggle('is-on', i === cur);
        if (pos[i] >= -1 && pos[i] <= v) { var im = s.querySelector('img'); if (im && im.loading === 'lazy') im.loading = 'eager'; }
      });
      panels.forEach(function (p, i) {
        var on = i === cur;
        p.classList.toggle('is-on', on);
        if (on) p.removeAttribute('aria-hidden'); else p.setAttribute('aria-hidden', 'true');
        $$('a,button', p).forEach(function (a) { if (on) a.removeAttribute('tabindex'); else a.setAttribute('tabindex', '-1'); });
      });
      dots.forEach(function (b, i) {
        b.classList.toggle('is-on', i === cur);
        if (i === cur) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
      });
      if (count) count.textContent = two(cur + 1) + ' / ' + two(n);
    }
    function layout() {
      var a = vis() === 3 ? 1 : 0;
      for (var i = 0; i < n; i++) put(i, (((i - cur + a + 1) % n) + n) % n - 1, true);
      settle(); mark();
    }
    function step(dir) {
      var v = vis(), mn = Math.min.apply(null, pos), mx = Math.max.apply(null, pos);
      if (dir > 0 && mx < v) put(pos.indexOf(mn), mn + n, true);
      if (dir < 0 && mn > -1) put(pos.indexOf(mx), mx - n, true);
      settle();
      for (var i = 0; i < n; i++) put(i, pos[i] - dir, false);
      cur = (cur + dir + n) % n;
      mark();
    }
    function go(k) {
      k = ((k % n) + n) % n;
      if (k === cur) return;
      var fwd = ((k - cur) % n + n) % n, dir = fwd <= n / 2 ? 1 : -1;
      var steps = dir > 0 ? fwd : n - fwd;
      if (steps > 1) { cur = (k - dir + n) % n; layout(); }
      step(dir);
    }
    top(); layout();
    window.addEventListener('load', top);

    root.addEventListener('animationend', function (e) {
      if (e.animationName === 'av-prog' && e.target.parentNode && e.target.parentNode.classList.contains('is-on')) step(1);
    });
    dots.forEach(function (b, i) { b.addEventListener('click', function () { go(i); }); });
    slides.forEach(function (s, i) { s.addEventListener('click', function () { if (i !== cur) go(i); }); });
    var dotsBox = root.querySelector('.av-hero__dots');
    if (dotsBox) dotsBox.addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      e.preventDefault(); step(e.key === 'ArrowRight' ? 1 : -1); dots[cur].focus();
    });

    var hold = { focus: false, away: false };
    function pause() { root.classList.toggle('is-paused', hold.focus || hold.away); }
    root.addEventListener('focusin', function (e) {
      var kb = false; try { kb = e.target.matches(':focus-visible'); } catch (x) {}
      hold.focus = kb; pause();
    });
    root.addEventListener('focusout', function () { hold.focus = false; pause(); });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (it) { hold.away = !it[0].isIntersecting; pause(); }, { threshold: 0.3 }).observe(root);
    }

    var sx = 0, sy = 0, touching = false;
    root.addEventListener('touchstart', function (e) { var t = e.touches[0]; sx = t.clientX; sy = t.clientY; touching = true; }, { passive: true });
    root.addEventListener('touchend', function (e) {
      if (!touching) return; touching = false;
      var t = e.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy;
      if (Math.abs(dx) > 44 && Math.abs(dx) > Math.abs(dy) * 1.3) step(dx < 0 ? 1 : -1);
    }, { passive: true });

    function relay() { layout(); }
    if (mq.addEventListener) mq.addEventListener('change', relay); else if (mq.addListener) mq.addListener(relay);
    root.addEventListener('shopify:block:select', function (e) {
      var i = slides.indexOf(e.target); if (i > -1) { hold.focus = true; pause(); go(i); }
    });
    root.addEventListener('shopify:block:deselect', function () { hold.focus = false; pause(); });
  }

  /* index: a picture follows the cursor */
  function index(root) {
    var peek = root.querySelector('.av-index__peek');
    var rows = $$('.av-index__row', root);
    if (!matchMedia('(hover:hover) and (pointer:fine)').matches) {
      /* touch: the row nearest the middle of the screen is the one in focus */
      var near = -1, fr = 0;
      var pick = function () {
        fr = 0;
        var mid = window.innerHeight * 0.5, best = -1, bd = 1e9;
        rows.forEach(function (r, i) {
          var b = r.getBoundingClientRect(), c = Math.abs((b.top + b.bottom) / 2 - mid);
          if (c < bd) { bd = c; best = i; }
        });
        if (best !== near) { near = best; rows.forEach(function (r, i) { r.classList.toggle('is-near', i === best); }); }
      };
      root.classList.add('is-live');
      window.addEventListener('scroll', function () { if (!fr) fr = requestAnimationFrame(pick); }, { passive: true });
      pick();
      return;
    }
    if (!peek) return;
    var img = peek.querySelector('img');
    var x = 0, y = 0, tx = 0, ty = 0, raf = 0, warm = false, placed = false;
    function tick() {
      x += (tx - x) * 0.2; y += (ty - y) * 0.2;
      peek.style.transform = 'translate3d(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px,0)';
      raf = (Math.abs(tx - x) > 0.4 || Math.abs(ty - y) > 0.4) ? requestAnimationFrame(tick) : 0;
    }
    root.addEventListener('pointermove', function (e) {
      tx = Math.min(e.clientX, window.innerWidth - 320); ty = Math.max(e.clientY, 220);
      if (!placed) { placed = true; x = tx; y = ty; }
      if (!raf) raf = requestAnimationFrame(tick);
    });
    rows.forEach(function (r) {
      r.addEventListener('pointerenter', function () {
        if (!warm) { warm = true; rows.forEach(function (o) { if (o.dataset.img) { new Image().src = o.dataset.img; } }); }
        if (r.dataset.img) { img.src = r.dataset.img; peek.classList.add('is-on'); }
      });
      r.addEventListener('pointerleave', function () { peek.classList.remove('is-on'); });
    });
  }

  /* quiz: whatever you pick, the answer is arverna */
  function quiz(root) {
    var opts = $$('.av-quiz__opt', root);
    opts.forEach(function (li) {
      var b = li.querySelector('.av-quiz__btn');
      if (!b) return;
      b.addEventListener('click', function () {
        opts.forEach(function (o) {
          o.classList.toggle('is-picked', o === li);
          var ob = o.querySelector('.av-quiz__btn'); if (ob) ob.setAttribute('aria-pressed', o === li ? 'true' : 'false');
        });
        root.classList.add('is-done');
      });
    });
  }

  /* long story short: scroll position drives the wordmark */
  function shortStory(root) {
    if (reduce) return;
    var raf = 0, pin = root.querySelector('.av-short__pin'), manual = false;
    function upd() {
      raf = 0;
      var r = root.getBoundingClientRect(), total = r.height - window.innerHeight;
      if (total <= 0) { root.style.setProperty('--t', 1); return; }
      var t = Math.max(0, Math.min(1, -r.top / total));
      root.style.setProperty('--t', t.toFixed(3));
      if (pin) {
        if (!manual && t > 0.02 && t < 0.98 && Math.abs(pin.getBoundingClientRect().top) > 3) manual = true;
        if (manual) pin.style.transform = 'translate3d(0,' + Math.round(t * total) + 'px,0)';
      }
    }
    function ask() { if (!raf) raf = requestAnimationFrame(upd); }
    window.addEventListener('scroll', ask, { passive: true });
    window.addEventListener('resize', ask);
    upd();
  }

  /* poster maker: make your own poster */
  function maker(root) {
    var canvas = root.querySelector('canvas'), input = root.querySelector('input[type=text]');
    if (!canvas || !canvas.getContext || !input) return;
    var ctx = canvas.getContext('2d'), W = 1080, H = 1350, M = 76;
    canvas.width = W; canvas.height = H;
    var pal = { ivory: ['#F5F2EC', '#2A2A28'], grey: ['#DDDDDA', '#2A2A28'], ink: ['#2A2A28', '#F5F2EC'] };
    var bg = 'ivory';
    var first = root.querySelector('.av-swatch[aria-pressed="true"]');
    if (first && pal[first.getAttribute('data-bg')]) bg = first.getAttribute('data-bg');
    var site = (root.getAttribute('data-site') || '').toUpperCase(), handle = (root.getAttribute('data-handle') || '').toUpperCase();
    var club = (root.getAttribute('data-label') || '').toUpperCase();
    var grain = null;

    function fontD(px) {
      var fam = px + 'px "Archivo AVX","Archivo AV","Arial Black",Arial,sans-serif';
      ctx.font = '900 expanded ' + fam;
      if (ctx.font.indexOf(px + 'px') < 0) ctx.font = '900 ' + fam;
    }
    function fontM(px) { ctx.font = '500 ' + px + 'px "Plex Mono AV",ui-monospace,Menlo,Consolas,monospace'; }
    function spacing(v) { try { if ('letterSpacing' in ctx) ctx.letterSpacing = v; } catch (e) {} }
    function text() {
      var t = (input.value || input.getAttribute('placeholder') || '').toLowerCase();
      t = t.replace(/[<>]/g, '').replace(/\s+/g, ' ').replace(/^\s+|[.\s]+$/g, '');
      return t.replace(/^(a\.|arverna)\s+/, '');
    }
    function tokens() {
      var w = text().split(' ').filter(Boolean), out = [];
      w.forEach(function (s, i) { out.push({ t: i === w.length - 1 ? s + '.' : s }); });
      if (!out.length) out.push({ t: '.' });
      return out;
    }
    function fit(toks) {
      var maxW = W - M * 2, maxH = 860;
      for (var px = 236; px >= 54; px -= 6) {
        fontD(px); spacing((-0.012 * px) + 'px');
        var sp = px * 0.3, dw = px * 0.254, lines = [[]], lw = 0, ok = true;
        for (var i = 0; i < toks.length; i++) {
          var w = ctx.measureText(toks[i].t).width + (toks[i].dot ? dw : 0);
          toks[i].w = w;
          if (w > maxW) { ok = false; break; }
          if (lw > 0 && lw + sp + w > maxW) { lines.push([]); lw = 0; }
          lw += (lw > 0 ? sp : 0) + w;
          lines[lines.length - 1].push(toks[i]);
        }
        if (ok && lines.length * px * 0.97 <= maxH) return { px: px, lines: lines, sp: sp };
      }
      return { px: 54, lines: [toks], sp: 16 };
    }
    function noise() {
      if (grain) return grain;
      grain = d.createElement('canvas'); grain.width = 270; grain.height = 270;
      var g = grain.getContext('2d'), im = g.createImageData(270, 270), s = 7;
      for (var i = 0; i < im.data.length; i += 4) {
        s = (s * 16807) % 2147483647;
        var v = s % 255;
        im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 11;
      }
      g.putImageData(im, 0, 0);
      return grain;
    }
    function label(x, y, px, col) {
      fontD(px); spacing('0px');
      var a = ctx.measureText('a').width, r = px * 0.1;
      ctx.fillStyle = col; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
      ctx.fillText('a', x, y + px * 0.78);
      ctx.beginPath(); ctx.arc(x + a + px * 0.07 + r, y + px * 0.2 + r, r, 0, Math.PI * 2); ctx.fill();
    }
    function draw() {
      var c = pal[bg], toks = tokens(), f = fit(toks);
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.fillStyle = c[0]; ctx.fillRect(0, 0, W, H);
      try { ctx.fillStyle = ctx.createPattern(noise(), 'repeat'); ctx.fillRect(0, 0, W, H); } catch (e) {}
      ctx.fillStyle = c[1]; ctx.textBaseline = 'alphabetic';
      fontM(25); spacing('3.5px');
      label(M, M, 118, c[1]);
      fontM(25); spacing('3.5px');
      ctx.textAlign = 'right'; ctx.fillText(club, W - M, M + 22);
      ctx.textAlign = 'left'; ctx.fillText(site, M, H - M);
      ctx.textAlign = 'right'; ctx.fillText(handle, W - M, H - M);
      ctx.fillRect(M, H - M - 58, W - M * 2, 3);
      ctx.textAlign = 'left';
      fontD(f.px); spacing((-0.012 * f.px) + 'px');
      var lh = f.px * 0.97, y = H - M - 58 - 54 - (f.lines.length - 1) * lh, sq = f.px * 0.206;
      f.lines.forEach(function (line) {
        var x = M;
        line.forEach(function (k) {
          ctx.fillText(k.t, x, y);
          x += k.w + f.sp;
        });
        y += lh;
      });
      spacing('0px');
    }
    function file(cb) {
      draw();
      if (!canvas.toBlob) { cb(null); return; }
      canvas.toBlob(function (b) { cb(b); }, 'image/png');
    }
    function name() { return 'arverna-' + (text().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40) || 'arverna') + '.png'; }

    input.addEventListener('input', draw);
    $$('.av-chip', root).forEach(function (b) {
      b.addEventListener('click', function () { input.value = b.getAttribute('data-line') || b.textContent; draw(); });
    });
    $$('.av-swatch', root).forEach(function (b) {
      b.addEventListener('click', function () {
        bg = pal[b.getAttribute('data-bg')] ? b.getAttribute('data-bg') : 'ivory';
        $$('.av-swatch', root).forEach(function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
        draw();
      });
    });
    var save = root.querySelector('[data-av-save]'), share = root.querySelector('[data-av-share]');
    if (save) save.addEventListener('click', function () {
      file(function (b) {
        if (!b) return;
        var a = d.createElement('a'), u = URL.createObjectURL(b);
        a.href = u; a.download = name(); d.body.appendChild(a); a.click(); a.remove();
        setTimeout(function () { URL.revokeObjectURL(u); }, 4000);
      });
    });
    if (share) {
      var can = false;
      try { can = !!(navigator.canShare && window.File && navigator.canShare({ files: [new File([''], 'a.png', { type: 'image/png' })] })); } catch (e) {}
      if (can) {
        share.hidden = false;
        share.addEventListener('click', function () {
          file(function (b) {
            if (!b) return;
            var f = new File([b], name(), { type: 'image/png' });
            navigator.share({ files: [f], text: text() + '. ' + handle.toLowerCase() }).catch(function () {});
          });
        });
      }
    }
    draw();
    if (d.fonts && d.fonts.load) {
      Promise.all([d.fonts.load('900 100px "Archivo AVX"'), d.fonts.load('500 25px "Plex Mono AV"')]).then(draw, draw);
      if (d.fonts.ready) d.fonts.ready.then(draw);
    }
  }

  /* the orbit: the dot of the mark drifts round its a as the page scrolls */
  function orbit() {
    if (window.__avOrb || reduce) return;
    window.__avOrb = 1;
    var fr = 0;
    function set() { fr = 0; html.style.setProperty('--av-orb', (Math.sin(window.scrollY / 260) * 34).toFixed(1) + 'deg'); }
    window.addEventListener('scroll', function () { if (!fr) fr = requestAnimationFrame(set); }, { passive: true });
    set();
  }

  function init() {
    orbit();
    boot('[data-av-hero]', hero);
    boot('[data-av-index]', index);
    boot('[data-av-quiz]', quiz);
    boot('[data-av-short]', shortStory);
    boot('[data-av-maker]', maker);
    reveal();
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', init); else init();
  d.addEventListener('shopify:section:load', init);
})();

/* ARVERNA wishlist. Plain JS, no dependencies. Saves live on the shopper's own device.
   Each save also reports to the trackers the store already runs (Meta pixel, Klaviyo, Shopify events). */
(function () {
  'use strict';
  var d = document, w = window, KEY = 'avWish', MAX = 60, mem = [];
  var ROOT = (w.Shopify && w.Shopify.routes && w.Shopify.routes.root) || '/';
  var MONEY = w.AV_MONEY || '{{amount}}';
  var LINE = ['0110110', '1001001', '1000001', '0100010', '0010100', '0001000'];
  var FULL = ['0110110', '1111111', '1111111', '0111110', '0011100', '0001000'];
  var cache = {}, panel = null, shared = null, lastFocus = null, toastT = 0;

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  function read() {
    try { var a = JSON.parse(localStorage.getItem(KEY) || '[]'); return Array.isArray(a) ? a : []; } catch (e) { return mem; }
  }
  function write(a) { mem = a = a.slice(0, MAX); try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) {} }
  function find(h) { var a = read(); for (var i = 0; i < a.length; i++) if (a[i].h === h) return a[i]; return null; }
  function handleOf(url) {
    var m = /\/products\/([^\/?#]+)/.exec(url || '');
    if (!m) return '';
    try { return decodeURIComponent(m[1]); } catch (e) { return m[1]; }
  }
  function urlOf(h) { return ROOT + 'products/' + encodeURIComponent(h); }
  function money(c) {
    var v = (Number(c) || 0) / 100, m = /\{\{\s*(\w+)\s*\}\}/.exec(MONEY), s;
    if (m && m[1] === 'amount_no_decimals') s = String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    else if (m && m[1] === 'amount_with_comma_separator') s = v.toFixed(2).replace('.', ',');
    else s = v.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    return m ? MONEY.replace(m[0], s).replace(/<[^>]+>/g, '') : s;
  }
  function getP(h) {
    if (!cache[h]) {
      cache[h] = fetch(urlOf(h) + '.js', { headers: { Accept: 'application/json' } })
        .then(function (r) { return r.ok ? r.json() : null; })
        .catch(function () { return null; });
    }
    return cache[h];
  }
  function img(src, wd) {
    if (!src) return '';
    return src + (src.indexOf('?') < 0 ? '?' : '&') + 'width=' + wd;
  }

  /* ---- the heart: drawn from the same square as the full stop ---- */
  /* every pixel is a full stop: a square with a hairline gap, so the heart reads as dot matrix */
  function heart() {
    var s = '<svg class="av-heart" viewBox="0 0 7 6" width="24" height="21" aria-hidden="true" focusable="false">', x, y, k;
    for (y = 0; y < 6; y++) for (x = 0; x < 7; x++) {
      k = (5 - y) * 2 + Math.abs(x - 3);
      if (LINE[y].charAt(x) === '1') s += '<rect class="av-heart__o" style="--k:' + k + '" x="' + (x + 0.08) + '" y="' + (y + 0.08) + '" width=".84" height=".84"/>';
      else if (FULL[y].charAt(x) === '1') s += '<rect class="av-heart__in" style="--k:' + k + '" x="' + (x + 0.08) + '" y="' + (y + 0.08) + '" width=".84" height=".84"/>';
    }
    return s + '</svg>';
  }

  /* motion helpers, shared with the bag (av-shop.js) */
  var calm = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function burst(el) {
    if (calm || !el) return;
    var r = el.getBoundingClientRect(), b = d.createElement('span'), i, html = '';
    b.className = 'av-burst';
    b.setAttribute('aria-hidden', 'true');
    b.style.left = (r.left + r.width / 2) + 'px';
    b.style.top = (r.top + r.height / 2) + 'px';
    for (i = 0; i < 10; i++) html += '<i style="--a:' + (i * 36 + 8) + 'deg;--r:' + (26 + (i % 3) * 9) + 'px;--s:' + (i % 2 ? 4 : 6) + 'px"></i>';
    b.innerHTML = html;
    d.body.appendChild(b);
    setTimeout(function () { b.remove(); }, 900);
  }
  function fly(src, from, to, done) {
    var tr = to && to.getBoundingClientRect();
    if (calm || !src || !from || !tr || !tr.width || !w.Element.prototype.animate) { if (done) done(); return; }
    var g = d.createElement('div'), size = Math.min(from.width, from.height, 140);
    g.className = 'av-fly';
    g.setAttribute('aria-hidden', 'true');
    g.style.cssText = 'left:' + (from.left + from.width / 2 - size / 2) + 'px;top:' + (from.top + from.height / 2 - size / 2) + 'px;width:' + size + 'px;height:' + size + 'px;background-image:url("' + String(src).replace(/"/g, '') + '")';
    d.body.appendChild(g);
    var dx = tr.left + tr.width / 2 - (from.left + from.width / 2), dy = tr.top + tr.height / 2 - (from.top + from.height / 2), sc = 10 / size;
    var a = g.animate([
      { transform: 'translate(0,0) scale(1)', opacity: 1 },
      { transform: 'translate(' + dx * 0.45 + 'px,' + (dy * 0.45 - 90) + 'px) scale(' + (sc + (1 - sc) * 0.45) + ')', opacity: 1, offset: 0.45 },
      { transform: 'translate(' + dx + 'px,' + dy + 'px) scale(' + sc + ')', opacity: 0.9 }
    ], { duration: 720, easing: 'cubic-bezier(.5,0,.3,1)' });
    a.onfinish = function () {
      g.remove();
      to.classList.remove('is-bump');
      void to.offsetWidth;
      to.classList.add('is-bump');
      if (done) done();
    };
  }
  function picOf(el) {
    var box = el && el.closest && (el.closest('product-card') || el.closest('.av-wl__it'));
    var im = box ? box.querySelector('img') : d.querySelector('.main-product__media img, .main-product img, main img');
    if (!im) return null;
    return { src: im.currentSrc || im.src || im.getAttribute('data-src'), rect: (box ? im : im).getBoundingClientRect() };
  }
  w.AVMotion = { burst: burst, fly: fly, picOf: picOf };

  /* ---- reporting ---- */
  function track(kind, it, src) {
    var price = it.p ? it.p / 100 : undefined;
    var cur = (w.Shopify && w.Shopify.currency && w.Shopify.currency.active) || undefined;
    var size = read().length;
    try {
      if (kind === 'add' && typeof w.fbq === 'function') {
        w.fbq('track', 'AddToWishlist', { content_ids: [String(it.id || it.h)], content_name: it.t, content_type: 'product', value: price, currency: cur });
      }
    } catch (e) {}
    try {
      var names = { add: 'Added to Wishlist', remove: 'Removed from Wishlist', cart: 'Added to Cart from Wishlist', share: 'Shared Wishlist' };
      var q = w._learnq || w.klaviyo;
      if (q && typeof q.push === 'function' && names[kind]) {
        q.push(['track', names[kind], { ProductID: it.id, ProductName: it.t, Handle: it.h, URL: it.h ? location.origin + urlOf(it.h) : undefined, ImageURL: it.img && it.img.indexOf('//') === 0 ? 'https:' + it.img : it.img, Price: price, Source: src, WishlistSize: size }]);
      }
    } catch (e) {}
    try {
      if (w.Shopify && w.Shopify.analytics && typeof w.Shopify.analytics.publish === 'function') {
        w.Shopify.analytics.publish('av_wishlist_' + kind, { handle: it.h, productId: it.id, title: it.t, price: price, currency: cur, source: src, wishlistSize: size });
      }
    } catch (e) {}
  }

  /* ---- saving ---- */
  function add(it, src, quiet) {
    if (!it || !it.h || find(it.h)) return;
    var a = read();
    a.unshift({ h: it.h, id: it.id || '', t: it.t || '', p: it.p || 0, img: it.img || '', at: Date.now() });
    write(a);
    try { sessionStorage.setItem('avWishHi', '1'); } catch (e) {}
    sync();
    if (!quiet) toast('saved', true);
    try { if (navigator.vibrate) navigator.vibrate(12); } catch (e) {}
    getP(it.h).then(function (p) {
      var list = read(), row = null, i;
      for (i = 0; i < list.length; i++) if (list[i].h === it.h) row = list[i];
      if (!row) return;
      if (p) {
        row.id = p.id; row.t = p.title; row.p = p.price; row.img = p.featured_image || row.img;
        write(list);
        if (panel && !panel.hidden) render();
      }
      track('add', row, src);
    });
  }
  function remove(h, src) {
    var it = find(h);
    if (!it) return;
    write(read().filter(function (x) { return x.h !== h; }));
    sync();
    track('remove', it, src);
  }
  function toggle(btn) {
    var h = btn.getAttribute('data-av-wish'), src = btn.getAttribute('data-av-src') || 'card';
    if (find(h)) { remove(h, src); toast('removed', false); }
    else {
      add({ h: h, id: btn.getAttribute('data-av-id'), t: btn.getAttribute('data-av-title') }, src);
      btn.classList.remove('is-pop');
      void btn.offsetWidth;
      btn.classList.add('is-pop');
      burst(btn);
      var nav = d.querySelector('.av-wish-nav__b'), pic = picOf(btn);
      if (nav && pic && src !== 'shared') fly(pic.src, pic.rect, nav);
    }
  }
  function paint(b) {
    var on = !!find(b.getAttribute('data-av-wish')), t = b.querySelector('.av-wish__t');
    b.setAttribute('aria-pressed', on ? 'true' : 'false');
    b.setAttribute('aria-label', (on ? 'Remove from wishlist: ' : 'Save to wishlist: ') + (b.getAttribute('data-av-title') || 'this piece'));
    if (t) t.textContent = on ? 'saved' : 'save';
  }
  function sync() {
    var n = read().length, i, els = d.querySelectorAll('[data-av-wish]');
    for (i = 0; i < els.length; i++) paint(els[i]);
    els = d.querySelectorAll('[data-av-wish-count]');
    for (i = 0; i < els.length; i++) { els[i].textContent = n; els[i].hidden = !n; }
    els = d.querySelectorAll('[data-av-wish-open]');
    for (i = 0; i < els.length; i++) els[i].setAttribute('aria-label', 'Open wishlist, ' + n + (n === 1 ? ' piece' : ' pieces') + ' saved');
    if (panel && !panel.hidden && !shared) render();
  }
  function mkBtn(it, cls, src) {
    var b = d.createElement('button');
    b.type = 'button';
    b.className = 'av-wish ' + cls;
    b.setAttribute('data-av-wish', it.h);
    b.setAttribute('data-av-id', it.id || '');
    b.setAttribute('data-av-title', it.t || '');
    b.setAttribute('data-av-src', src);
    b.innerHTML = heart() + '<span class="av-wish__t"></span>';
    paint(b);
    return b;
  }

  /* ---- where the hearts go ---- */
  function cards(root) {
    var list = (root || d).querySelectorAll('product-card:not([data-av-w])'), i, c, h, media;
    for (i = 0; i < list.length; i++) {
      c = list[i];
      c.setAttribute('data-av-w', '1');
      h = handleOf(c.getAttribute('data-url'));
      if (!h) continue;
      media = c.querySelector('.product-card__media') || c;
      media.classList.add('av-wish-host');
      media.appendChild(mkBtn({ h: h, id: c.getAttribute('data-product-id'), t: c.getAttribute('data-product-title') }, 'av-wish--card', 'card'));
    }
  }
  function productPage() {
    var t = d.querySelector('.main-product__title'), h = handleOf(location.pathname);
    if (!t || !h || d.querySelector('.av-wish--pdp,.av-wish--buy')) return;
    var meta = w.ShopifyAnalytics && w.ShopifyAnalytics.meta && w.ShopifyAnalytics.meta.product;
    var row = d.querySelector('.main-product__form-buttons--addtocart');
    var b = mkBtn({ h: h, id: meta && meta.id, t: (t.textContent || '').trim() }, row ? 'av-wish--buy' : 'av-wish--pdp', 'product');
    if (row) { row.classList.add('av-buyrow'); row.appendChild(b); }
    else t.parentNode.insertBefore(b, t.nextSibling);
  }
  function nav() {
    var cart = d.querySelector('.header__utils__item--cart');
    if (!cart || d.querySelector('.av-wish-nav')) return;
    var li = d.createElement('li');
    li.className = 'header__utils__item av-wish-nav';
    li.innerHTML = '<button type="button" class="av-wish-nav__b" data-av-wish-open>' + heart() + '<span class="av-wish-nav__n" data-av-wish-count hidden></span></button>';
    cart.parentNode.insertBefore(li, cart);
  }

  /* Shopify's preview bar sits over the bottom of the screen; keep clear of it */
  function pbar() { d.documentElement.style.setProperty('--av-pbar', (d.getElementById('PBarNextFrame') ? 64 : 0) + 'px'); }

  /* ---- toast ---- */
  function toast(msg, withLink) {
    var t = d.querySelector('.av-toast');
    if (!t) {
      t = d.createElement('div');
      t.className = 'av-toast';
      t.setAttribute('role', 'status');
      t.setAttribute('aria-live', 'polite');
      d.body.appendChild(t);
    }
    t.innerHTML = '<span class="av-toast__m">' + esc(msg) + '<i class="av-dot"></i></span>' + (withLink ? '<button type="button" class="av-toast__b" data-av-wish-open>view list</button>' : '');
    pbar();
    t.classList.add('is-on');
    clearTimeout(toastT);
    toastT = setTimeout(function () { t.classList.remove('is-on'); }, withLink ? 5200 : 2800);
  }

  /* ---- the list ---- */
  function build() {
    panel = d.createElement('div');
    panel.className = 'av-wl';
    panel.hidden = true;
    panel.innerHTML = '<section class="av-wl__sheet" role="dialog" aria-modal="true" aria-labelledby="AvWlT" tabindex="-1">' +
      '<header class="av-wl__top"><p class="av-m av-wl__label" data-av-wl-label></p>' +
      '<button type="button" class="av-m av-wl__x" data-av-wl-close>close</button>' +
      '<h2 class="av-h av-wl__t" id="AvWlT" data-av-wl-title></h2></header>' +
      '<div class="av-wl__body" data-av-wl-body></div>' +
      '<footer class="av-wl__foot" data-av-wl-foot></footer></section>';
    d.body.appendChild(panel);
    panel.addEventListener('keydown', function (e) {
      if (e.key !== 'Tab') return;
      var f = panel.querySelectorAll('a[href],button:not([disabled])'), first = f[0], last = f[f.length - 1];
      if (!first) return;
      if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
    });
  }
  function open(list) {
    if (!panel) build();
    shared = list && list.length ? list : null;
    lastFocus = d.activeElement;
    pbar();
    panel.hidden = false;
    d.documentElement.classList.add('av-wl-on');
    render();
    requestAnimationFrame(function () { panel.classList.add('is-on'); });
    var sh = panel.querySelector('.av-wl__sheet');
    if (sh) sh.focus();
  }
  function close() {
    if (!panel || panel.hidden) return;
    panel.classList.remove('is-on');
    d.documentElement.classList.remove('av-wl-on');
    setTimeout(function () { panel.hidden = true; }, 420);
    shared = null;
    if (lastFocus && lastFocus.focus) try { lastFocus.focus(); } catch (e) {}
  }
  function row(it, i) {
    var u = urlOf(it.h), name = esc(it.t || it.h);
    return '<article class="av-wl__it" data-h="' + esc(it.h) + '" style="--i:' + i + '">' +
      '<a class="av-wl__img" href="' + u + '" tabindex="-1" aria-hidden="true">' + (it.img ? '<img src="' + esc(img(it.img, 240)) + '" alt="" loading="lazy" width="120" height="160">' : '') + '</a>' +
      '<div class="av-wl__info"><a class="av-wl__name" href="' + u + '">' + name + '</a>' +
      '<p class="av-m av-wl__price" data-price>' + (it.p ? esc(money(it.p)) : '&nbsp;') + '</p>' +
      '<div class="av-wl__sizes" data-sizes></div></div>' +
      (shared
        ? '<span class="av-wl__act" data-slot></span>'
        : '<button type="button" class="av-m av-wl__rm" data-av-wl-rm="' + esc(it.h) + '" aria-label="Remove ' + name + '">remove</button>') +
      '</article>';
  }
  function fill(el, it) {
    getP(it.h).then(function (p) {
      if (!el.isConnected) return;
      var price = el.querySelector('[data-price]'), sizes = el.querySelector('[data-sizes]'), pic = el.querySelector('.av-wl__img'), nm = el.querySelector('.av-wl__name');
      if (!p) { price.textContent = 'no longer in the shop'; el.classList.add('is-gone'); return; }
      nm.textContent = p.title;
      if (!pic.firstChild && p.featured_image) pic.innerHTML = '<img src="' + esc(img(p.featured_image, 240)) + '" alt="" loading="lazy" width="120" height="160">';
      var html = esc(money(p.price));
      if (it.p && p.price < it.p) html += ' <span class="av-wl__note">was ' + esc(money(it.p)) + '</span>';
      price.innerHTML = html;
      if (!p.available) { sizes.innerHTML = '<span class="av-m av-wl__out">sold out</span>'; return; }
      var vs = (p.variants || []).filter(function (v) { return v.available; });
      if ((p.options || []).length > 1) { sizes.innerHTML = '<a class="av-m av-wl__sz av-wl__sz--go" href="' + urlOf(it.h) + '">choose options</a>'; return; }
      sizes.innerHTML = vs.slice(0, 8).map(function (v) {
        var label = /^default title$/i.test(v.title) ? 'add to bag' : v.title;
        return '<button type="button" class="av-m av-wl__sz" data-av-wl-add="' + v.id + '" data-h="' + esc(it.h) + '" aria-label="Add ' + esc(p.title) + ', ' + esc(label) + ', to bag">' + esc(label) + '</button>';
      }).join('');
    });
  }
  function render() {
    var items = shared ? shared.map(function (h) { return { h: h, t: '' }; }) : read();
    var n = items.length, body = panel.querySelector('[data-av-wl-body]'), foot = panel.querySelector('[data-av-wl-foot]');
    panel.querySelector('[data-av-wl-title]').innerHTML = shared ? 'a<i class="av-dot"></i> list, sent to you<i class="av-dot"></i>' : 'a<i class="av-dot"></i> wishlist<i class="av-dot"></i>';
    panel.querySelector('[data-av-wl-label]').textContent = (n < 10 ? '0' : '') + n + (n === 1 ? ' piece' : ' pieces') + (shared ? ' / from a friend' : ' / saved on this device');
    if (!n) {
      body.innerHTML = '<div class="av-wl__empty"><p class="av-h av-wl__e1">nothing here yet<i class="av-dot"></i></p><p class="av-wl__e2">tap the heart on anything you like. it waits for you here.</p><a class="av-btn" href="' + ROOT + 'collections/shop-all">start with a.</a></div>';
      foot.innerHTML = '';
      return;
    }
    body.innerHTML = items.map(row).join('');
    var els = body.querySelectorAll('.av-wl__it'), i, slot;
    for (i = 0; i < els.length; i++) {
      fill(els[i], items[i]);
      slot = els[i].querySelector('[data-slot]');
      if (slot) slot.appendChild(mkBtn({ h: items[i].h }, 'av-wish--row', 'shared'));
    }
    foot.innerHTML = shared
      ? '<button type="button" class="av-btn" data-av-wl-all>save all</button><button type="button" class="av-btn av-btn--line" data-av-wl-mine>my list</button>'
      : '<button type="button" class="av-btn" data-av-wl-share>send a. list</button><p class="av-m av-wl__hint">a link to your list, for a friend or for later.</p>';
  }
  function addToBag(btn) {
    var id = btn.getAttribute('data-av-wl-add'), h = btn.getAttribute('data-h'), old = btn.textContent;
    btn.disabled = true;
    btn.textContent = '...';
    fetch(ROOT + 'cart/add.js', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify({ id: Number(id), quantity: 1 }) })
      .then(function (r) { if (!r.ok) throw new Error('cart'); return r.json(); })
      .then(function () {
        btn.textContent = 'in your bag';
        btn.classList.add('is-done');
        track('cart', find(h) || { h: h }, 'list');
        return fetch(ROOT + 'cart.js', { headers: { Accept: 'application/json' } }).then(function (r) { return r.json(); }).then(function (c) {
          var els = d.querySelectorAll('.cart-item-count'), i;
          for (i = 0; i < els.length; i++) els[i].textContent = c.item_count;
        });
      })
      .catch(function () { btn.disabled = false; btn.textContent = old; toast('could not add that, try again', false); });
  }
  function share() {
    var a = read();
    if (!a.length) return;
    var url = location.origin + ROOT + '?a-list=' + a.slice(0, 30).map(function (x) { return encodeURIComponent(x.h); }).join(',');
    track('share', { h: '', t: a.length + ' pieces' }, 'list');
    if (navigator.share) { navigator.share({ title: 'a. wishlist', text: 'my arverna wishlist', url: url }).catch(function () {}); return; }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(function () { toast('link copied', false); }, function () { w.prompt('Copy this link', url); });
    } else w.prompt('Copy this link', url);
  }

  /* ---- wiring ---- */
  d.addEventListener('click', function (e) {
    var t = e.target, b;
    if (!t || !t.closest) return;
    if ((b = t.closest('[data-av-wish]'))) { e.preventDefault(); e.stopPropagation(); toggle(b); return; }
    if ((b = t.closest('[data-av-wish-open]'))) { e.preventDefault(); open(); return; }
    if (!panel) return;
    if (t === panel || t.closest('[data-av-wl-close]')) { close(); return; }
    if ((b = t.closest('[data-av-wl-rm]'))) { remove(b.getAttribute('data-av-wl-rm'), 'list'); return; }
    if ((b = t.closest('[data-av-wl-add]'))) { addToBag(b); return; }
    if (t.closest('[data-av-wl-share]')) { share(); return; }
    if (t.closest('[data-av-wl-mine]')) { shared = null; render(); return; }
    if (t.closest('[data-av-wl-all]')) {
      (shared || []).forEach(function (h) { add({ h: h }, 'shared', true); });
      toast('all saved', false);
      shared = null;
      render();
    }
  }, true);
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && panel && !panel.hidden) close(); });
  w.addEventListener('storage', function (e) { if (e.key === KEY) sync(); });

  /* a quiet reminder when someone comes back with pieces saved */
  function hello() {
    var a = read();
    try {
      if (!a.length || sessionStorage.getItem('avWishHi')) return;
      sessionStorage.setItem('avWishHi', '1');
    } catch (e) { return; }
    setTimeout(function () {
      if (panel && !panel.hidden) return;
      Promise.all(a.slice(0, 8).map(function (x) { return getP(x.h); })).then(function (ps) {
        var drop = ps.some(function (p, i) { return p && a[i].p && p.price < a[i].p; });
        toast(drop ? 'price drop' : a.length + ' saved', true);
      });
    }, 4200);
  }
  function start() {
    nav();
    cards(d);
    productPage();
    sync();
    if (w.MutationObserver) {
      var t = 0;
      new MutationObserver(function () { clearTimeout(t); t = setTimeout(function () { cards(d); }, 120); }).observe(d.body, { childList: true, subtree: true });
    }
    hello();
    var m = /[?&]a-list=([^&#]+)/.exec(location.search);
    if (m) {
      var hs = m[1].split(',').map(function (x) { try { return decodeURIComponent(x); } catch (e) { return ''; } })
        .filter(function (x) { return x && x.length < 200 && !/[\/?#<>"'\s]/.test(x); }).slice(0, 30);
      if (hs.length) open(hs);
    }
  }
  w.AVWish = { open: open, add: add, remove: remove, list: read };
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', start); else start();
})();

/* ARVERNA shop layer: pixel icons, the menu, add to bag, the bag sheet and the cart page.
   Plain JS, no dependencies. Every part starts on its own so one failure cannot stop the others. */
(function () {
  'use strict';
  var d = document, w = window, html = d.documentElement;
  var ROOT = (w.Shopify && w.Shopify.routes && w.Shopify.routes.root) || '/';
  var MONEY = w.AV_MONEY || '{{amount}}';
  var FREE = Number(w.AV_FREE) || 0;
  var calm = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var bag = null, bagShown = false, lastFocus = null;

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  function money(c) {
    var v = (Number(c) || 0) / 100, m = /\{\{\s*(\w+)\s*\}\}/.exec(MONEY), s;
    if (m && m[1] === 'amount_no_decimals') s = String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    else if (m && m[1] === 'amount_with_comma_separator') s = v.toFixed(2).replace('.', ',');
    else s = v.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    return m ? MONEY.replace(m[0], s).replace(/<[^>]+>/g, '') : s;
  }
  function img(src, wd) { return src ? src + (src.indexOf('?') < 0 ? '?' : '&') + 'width=' + wd : ''; }
  function boot(name, fn) { try { fn(); } catch (e) { if (w.console) console.warn('[av-shop] ' + name, e); } }
  function motion() { return w.AVMotion || { burst: function () {}, fly: function (a, b, c, done) { if (done) done(); }, picOf: function () { return null; } }; }

  /* ---------- line icons: one hairline weight, and the orbit dot where something is waiting ---------- */
  function svg(cls, body) { return '<svg class="av-ic ' + cls + '" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false">' + body + '</svg>'; }
  function bagIcon(cls) { return svg(cls, '<path class="av-ic__l" d="M8.6 8.4V7.2a3.4 3.4 0 0 1 6.8 0v1.2"/><path class="av-ic__l" d="M4.8 8.4h14.4l-1.1 10.9a1.6 1.6 0 0 1-1.6 1.4H7.5a1.6 1.6 0 0 1-1.6-1.4z"/><circle class="av-ic__dot" cx="19.6" cy="4.6" r="2.1"/>'); }
  function meIcon(cls) { return svg(cls, '<circle class="av-ic__head" cx="12" cy="7.6" r="3.3"/><path class="av-ic__l" d="M4.9 20.4c.9-4 3.7-6.2 7.1-6.2s6.2 2.2 7.1 6.2"/>'); }
  function burger() { return svg('av-burger', '<path class="av-burger__a" d="M3.5 9h17"/><path class="av-burger__b" d="M3.5 15h17"/>'); }
  function icons() {
    var cart = d.getElementById('cart-icon');
    if (cart && !cart.querySelector('.av-bagicon')) {
      var old = cart.querySelector(':scope > svg');
      if (old) { old.insertAdjacentHTML('afterend', bagIcon('av-bagicon')); old.remove(); }
    }
    var acc = d.querySelector('.header__utils a[href*="/account"]');
    if (acc && !acc.querySelector('.av-meicon')) {
      var o2 = acc.querySelector('svg');
      if (o2) { o2.insertAdjacentHTML('afterend', meIcon('av-meicon')); o2.remove(); }
    }
    var sum = d.querySelector('summary.menu-drawer-icon');
    if (sum && !sum.querySelector('.av-burger')) {
      var sp = sum.querySelector(':scope > span') || sum;
      sp.innerHTML = burger();
    }
    count();
  }
  function count(n) {
    var c = d.querySelector('#cart-icon .cart-item-count');
    if (n == null) n = c ? parseInt(c.textContent, 10) || 0 : 0;
    var els = d.querySelectorAll('.cart-item-count'), i;
    for (i = 0; i < els.length; i++) { els[i].textContent = n; els[i].hidden = false; els[i].classList.toggle('av-zero', !n); }
    var b = d.querySelector('.av-bagicon');
    if (b) b.classList.toggle('is-full', n > 0);
  }

  /* ---------- the menu ---------- */
  function menu() {
    var drawer = d.getElementById('menu-drawer');
    if (!drawer || drawer.getAttribute('data-av')) return;
    drawer.setAttribute('data-av', '1');
    var lists = drawer.querySelectorAll('.menu-drawer__menu'), i, j, li, it, n;
    for (i = 0; i < lists.length; i++) {
      li = lists[i].children;
      n = 0;
      for (j = 0; j < li.length; j++) {
        it = li[j].querySelector('.menu-drawer__menu-item');
        if (!it || it.closest('.menu-drawer__menu') !== lists[i]) continue;
        n++;
        li[j].style.setProperty('--i', n);
        it.insertAdjacentHTML('afterbegin', '<span class="av-mn" aria-hidden="true">' + (n < 10 ? '0' : '') + n + '</span>');
        if (/sale/i.test(it.textContent)) li[j].classList.add('av-mn-sale');
      }
    }
    var q = drawer.querySelector('.menu-drawer__search input[type="search"]');
    if (q) q.setAttribute('placeholder', 'search jackets, dresses');
    var utils = drawer.querySelector('.menu-drawer__utils');
    if (utils && !utils.querySelector('.av-mfoot')) {
      var ig = w.AV_IG ? '<a class="av-mfoot__l" href="' + esc(w.AV_IG) + '" target="_blank" rel="noopener">instagram<span>@arvernacom</span></a>' : '';
      utils.insertAdjacentHTML('beforeend',
        '<div class="av-mfoot"><button type="button" class="av-mfoot__l" data-av-wish-open>wishlist<span data-av-wish-count-m>00</span></button>' + ig + '</div>' +
        '<p class="av-mline" aria-hidden="true"><span>in orbit &nbsp;/&nbsp; arverna &nbsp;/&nbsp; in orbit &nbsp;/&nbsp; arverna &nbsp;/&nbsp; in orbit &nbsp;/&nbsp; arverna &nbsp;/&nbsp;</span><span>in orbit &nbsp;/&nbsp; arverna &nbsp;/&nbsp; in orbit &nbsp;/&nbsp; arverna &nbsp;/&nbsp; in orbit &nbsp;/&nbsp; arverna &nbsp;/&nbsp;</span></p>');
    }
    drawer.insertAdjacentHTML('beforeend', '<span class="av-mmark" aria-hidden="true"><span class="av-lbl"><span>a</span><i></i></span></span>');
    var wc = function () {
      var el = drawer.querySelector('[data-av-wish-count-m]'), n2 = 0;
      try { n2 = (JSON.parse(localStorage.getItem('avWish') || '[]') || []).length; } catch (e) {}
      if (el) el.textContent = (n2 < 10 ? '0' : '') + n2;
    };
    wc();
    var det = drawer.closest('details');
    if (det) det.addEventListener('toggle', wc);
    w.addEventListener('storage', wc);
  }

  /* ---------- product page: sizes, add to bag, sticky bar ---------- */
  function sizes() {
    var groups = d.querySelectorAll('.main-product__selector .main-product__form-group'), i;
    for (i = 0; i < groups.length; i++) (function (g) {
      if (g.previousElementSibling && g.previousElementSibling.classList.contains('av-size')) return;
      var box = g.closest('[role="group"]'), nameEl = box && box.querySelector('[id^="Product-"] span:not([data-option-value])');
      var name = (nameEl && nameEl.textContent.trim()) || 'size';
      var p = d.createElement('p');
      p.className = 'av-m av-size';
      g.parentNode.insertBefore(p, g);
      var paint = function () {
        var c = g.querySelector('input:checked');
        p.innerHTML = esc(name.toLowerCase()) + ' <b>' + esc(c ? c.value : '') + '</b>';
      };
      paint();
      g.addEventListener('change', paint);
    })(groups[i]);
  }
  function buyButtons(root) {
    var list = (root || d).querySelectorAll('form[action*="/cart/add"] button[name="add"]:not([data-av-b])'), i, b, t;
    for (i = 0; i < list.length; i++) {
      b = list[i];
      b.setAttribute('data-av-b', '1');
      b.classList.add('av-add');
      t = b.querySelector('.button__text');
      if (t && /add to cart/i.test(t.textContent)) t.textContent = 'add to bag';
      b.insertAdjacentHTML('beforeend', '<span class="av-load" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span>');
    }
  }
  function quick(root) {
    var list = (root || d).querySelectorAll('.product-card__form__btn:not([data-av-q])'), i, b;
    for (i = 0; i < list.length; i++) {
      b = list[i];
      b.setAttribute('data-av-q', '1');
      var keep = b.querySelector('.visually-hidden');
      b.innerHTML = (keep ? keep.outerHTML : '<span class="visually-hidden">Add to bag</span>') + bagIcon('av-qicon');
    }
  }
  function sticky() {
    var real = d.querySelector('.main-product form[action*="/cart/add"] button[name="add"], product-form form[action*="/cart/add"] button[name="add"]');
    if (!real || d.querySelector('.av-sticky') || !w.IntersectionObserver) return;
    var title = d.querySelector('.main-product__title');
    var bar = d.createElement('div');
    bar.className = 'av-sticky';
    bar.setAttribute('aria-hidden', 'true');
    bar.innerHTML = '<div class="av-sticky__i"><p class="av-sticky__t">' + esc(title ? title.textContent.trim() : '') + '</p><p class="av-m av-sticky__m" data-meta></p></div>' +
      '<button type="button" class="av-btn av-sticky__b" tabindex="-1">add to bag</button>';
    d.body.appendChild(bar);
    var meta = bar.querySelector('[data-meta]');
    var paint = function () {
      var pr = d.querySelector('.main-product__meta .price__sale .money, .main-product__meta .price .money, .main-product__meta .money');
      var sz = d.querySelector('.main-product__selector input:checked');
      meta.textContent = (sz ? sz.value + ' / ' : '') + (pr ? pr.textContent.trim() : '');
      var dis = real.disabled || real.getAttribute('aria-disabled') === 'true';
      bar.querySelector('button').textContent = dis ? 'sold out' : 'add to bag';
      bar.classList.toggle('is-off', !!dis);
    };
    bar.querySelector('button').addEventListener('click', function () {
      if (real.disabled) return;
      real.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'center' });
      setTimeout(function () { real.click(); }, calm ? 0 : 380);
    });
    new IntersectionObserver(function (es) {
      var e = es[0], show = !e.isIntersecting && e.boundingClientRect.top < 0;
      if (show) paint();
      bar.classList.toggle('is-on', show);
      bar.setAttribute('aria-hidden', show ? 'false' : 'true');
    }).observe(real);
    d.addEventListener('change', function (e) { if (e.target && e.target.closest && e.target.closest('.main-product__selector')) setTimeout(paint, 300); });
  }

  /* ---------- adding to the bag ---------- */
  function addFrom(form, btn) {
    if (btn.classList.contains('is-busy')) return;
    var fd = new FormData(form);
    if (!fd.get('id')) { form.submit(); return; }
    btn.classList.add('is-busy');
    btn.setAttribute('aria-busy', 'true');
    var started = Date.now();
    fetch(ROOT + 'cart/add.js', { method: 'POST', body: fd, headers: { Accept: 'application/json', 'X-Requested-With': 'XMLHttpRequest' } })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok || j.status) throw j; return j; }); })
      .then(function (item) {
        return fetch(ROOT + 'cart.js', { headers: { Accept: 'application/json' } }).then(function (r) { return r.json(); }).then(function (cart) { return { item: item, cart: cart }; });
      })
      .then(function (res) {
        var wait = Math.max(0, (calm ? 0 : 640) - (Date.now() - started));
        setTimeout(function () {
          btn.classList.remove('is-busy');
          btn.removeAttribute('aria-busy');
          btn.classList.add('is-done');
          var tx = btn.querySelector('.button__text'), was = tx ? tx.textContent : '';
          if (tx) tx.textContent = 'in your bag';
          setTimeout(function () { btn.classList.remove('is-done'); if (tx) tx.textContent = was; }, 2400);
          var modal = btn.closest('modal-dialog, quick-view, [role="dialog"]');
          var target = d.getElementById('cart-icon');
          var pic = motion().picOf(btn);
          if (!pic && res.item.image) pic = { src: res.item.image, rect: btn.getBoundingClientRect() };
          if (modal) {
            var x = modal.querySelector('[id^="ModalClose"], .modal__close-button, button[aria-label*="lose"]');
            if (x) x.click();
          }
          motion().burst(btn);
          var go = function () { count(res.cart.item_count); openBag(res.item, res.cart); };
          if (pic && target) motion().fly(pic.src, pic.rect, target.querySelector('.av-bagicon') || target, go); else go();
          try { d.dispatchEvent(new CustomEvent('av:cart', { detail: res })); } catch (e) {}
        }, wait);
      })
      .catch(function (err) {
        btn.classList.remove('is-busy');
        btn.removeAttribute('aria-busy');
        var msg = (err && (err.description || err.message)) || 'could not add that. try again.';
        btn.classList.add('is-err');
        var t = btn.querySelector('.button__text'), old = t ? t.textContent : '';
        if (t) t.textContent = String(msg).toLowerCase().slice(0, 60);
        setTimeout(function () { btn.classList.remove('is-err'); if (t) t.textContent = old; }, 3200);
      });
  }
  function intercept() {
    d.addEventListener('submit', function (e) {
      var f = e.target;
      if (!f || !f.getAttribute || !/\/cart\/add/.test(f.getAttribute('action') || '')) return;
      if (!w.fetch || !w.FormData) return;
      var btn = e.submitter || f.querySelector('button[name="add"], button[type="submit"]');
      if (!btn || btn.getAttribute('aria-haspopup') === 'dialog') return;
      e.preventDefault();
      e.stopImmediatePropagation();
      addFrom(f, btn);
    }, true);
  }

  /* ---------- the bag sheet ---------- */
  function meter(sub, prev) {
    if (!FREE) return '';
    var n = 20, on = Math.min(n, Math.floor(sub / FREE * n)), was = Math.min(n, Math.floor((prev || 0) / FREE * n)), s = '', i;
    for (i = 0; i < n; i++) s += '<i class="' + (i < on ? 'is-on' : '') + (i >= was && i < on ? ' is-new' : '') + '" style="--k:' + Math.max(0, i - was) + '"></i>';
    var left = FREE - sub;
    return '<div class="av-meter"><p class="av-m av-meter__t">' + (left > 0 ? esc(money(left)) + ' to free delivery' : 'free delivery is yours.') + '</p><div class="av-meter__b" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' + Math.min(100, Math.round(sub / FREE * 100)) + '" aria-label="Progress to free delivery">' + s + '</div></div>';
  }
  function buildBag() {
    bag = d.createElement('div');
    bag.className = 'av-bag';
    bag.hidden = true;
    bag.innerHTML = '<section class="av-bag__sheet" role="dialog" aria-modal="true" aria-labelledby="AvBagT" tabindex="-1">' +
      '<header class="av-bag__top"><p class="av-m av-bag__label" data-label></p><button type="button" class="av-m av-bag__x" data-av-bag-close>close</button>' +
      '<h2 class="av-h av-bag__t" id="AvBagT">in the bag.</h2></header>' +
      '<div class="av-bag__body" data-body></div>' +
      '<footer class="av-bag__foot" data-foot></footer></section>';
    d.body.appendChild(bag);
    bag.addEventListener('click', function (e) {
      if (e.target === bag || (e.target.closest && e.target.closest('[data-av-bag-close]'))) closeBag();
    });
    bag.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { closeBag(); return; }
      if (e.key !== 'Tab') return;
      var f = bag.querySelectorAll('a[href],button:not([disabled])'), first = f[0], last = f[f.length - 1];
      if (!first) return;
      if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
    });
  }
  var prevSub = 0;
  function openBag(item, cart) {
    if (!bag) buildBag();
    var n = cart.item_count, sub = cart.total_price;
    var prev = Math.max(0, sub - (item.final_line_price || item.price * item.quantity || 0));
    bag.querySelector('[data-label]').textContent = (n < 10 ? '0' : '') + n + (n === 1 ? ' piece' : ' pieces') + ' / added just now';
    var opts = (item.options_with_values || []).filter(function (o) { return !/^title$/i.test(o.name); }).map(function (o) { return esc(o.name.toLowerCase()) + ' ' + esc(o.value); }).join(' / ');
    bag.querySelector('[data-body]').innerHTML =
      '<article class="av-bag__it"><a class="av-bag__img" href="' + esc(item.url) + '">' + (item.image ? '<img src="' + esc(img(item.image, 300)) + '" alt="" width="150" height="200">' : '') + '</a>' +
      '<div><a class="av-bag__name" href="' + esc(item.url) + '">' + esc(item.product_title || item.title) + '</a>' +
      '<p class="av-m av-bag__opt">' + (opts || '&nbsp;') + '</p><p class="av-m av-bag__price">' + esc(money(item.final_price || item.price)) + (item.quantity > 1 ? ' &times; ' + item.quantity : '') + '</p></div></article>' +
      meter(sub, prev) +
      '<div class="av-recs" data-recs hidden><p class="av-m av-recs__t">pairs well with</p><div class="av-recs__row" data-row></div></div>';
    bag.querySelector('[data-foot]').innerHTML =
      '<div class="av-bag__sum"><p class="av-m">subtotal</p><p class="av-bag__total">' + esc(money(sub)) + '</p></div>' +
      '<a class="av-btn av-bag__go" href="' + ROOT + 'checkout">checkout</a>' +
      '<a class="av-btn av-btn--line av-bag__view" href="' + ROOT + 'cart">view bag</a>' +
      '<button type="button" class="av-m av-bag__more" data-av-bag-close>keep looking</button>';
    recs(item.product_id);
    lastFocus = d.activeElement;
    bag.hidden = false;
    html.classList.add('av-bag-on');
    requestAnimationFrame(function () { requestAnimationFrame(function () { bag.classList.add('is-on'); }); });
    var sh = bag.querySelector('.av-bag__sheet');
    if (sh) sh.focus({ preventScroll: true });
    bagShown = true;
    prevSub = sub;
  }
  function closeBag() {
    if (!bag || bag.hidden) return;
    bag.classList.remove('is-on');
    html.classList.remove('av-bag-on');
    setTimeout(function () { bag.hidden = true; }, 460);
    if (lastFocus && lastFocus.focus) try { lastFocus.focus({ preventScroll: true }); } catch (e) {}
  }
  function recs(pid) {
    if (!pid) return;
    fetch(ROOT + 'recommendations/products.json?product_id=' + encodeURIComponent(pid) + '&limit=6', { headers: { Accept: 'application/json' } })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) {
        var ps = j && j.products ? j.products.filter(function (p) { return p.id !== pid && p.available; }).slice(0, 6) : [];
        var box = bag && bag.querySelector('[data-recs]');
        if (!box || !ps.length) return;
        box.querySelector('[data-row]').innerHTML = ps.map(function (p, i) {
          return '<a class="av-rec" href="' + esc(p.url) + '" style="--i:' + i + '"><span class="av-rec__img">' + (p.featured_image ? '<img src="' + esc(img(p.featured_image, 300)) + '" alt="" loading="lazy" width="150" height="200">' : '') + '</span>' +
            '<span class="av-rec__n">' + esc(p.title) + '</span><span class="av-m av-rec__p">' + esc(money(p.price)) + '</span></a>';
        }).join('');
        box.hidden = false;
      }).catch(function () {});
  }

  /* ---------- the cart page ---------- */
  function cartPage() {
    var root = d.getElementById('main-cart-items');
    if (!root) return;
    html.classList.add('av-cartpage');
    var apply = function () {
      var t = root.querySelector('.cart-items__title');
      var n = root.querySelectorAll('.cart-item').length, q = 0, i, inputs = root.querySelectorAll('.cart-item .quantity__input');
      for (i = 0; i < inputs.length; i++) q += parseInt(inputs[i].value, 10) || 0;
      if (t && !t.getAttribute('data-av')) {
        t.setAttribute('data-av', '1');
        t.innerHTML = '<span class="av-h av-cart__t">your bag.</span>';
      }
      if (t) {
        var lab = root.querySelector('.av-cart__n');
        if (!lab) { lab = d.createElement('p'); lab.className = 'av-m av-cart__n'; t.parentNode.insertBefore(lab, t); }
        lab.textContent = (q < 10 ? '0' : '') + q + (q === 1 ? ' piece' : ' pieces');
      }
      var note = root.querySelector('.free-shipping-notification');
      if (note && !note.getAttribute('data-av')) {
        note.setAttribute('data-av', '1');
        var bar = note.querySelector('[role="progressbar"]'), val = bar ? parseFloat(bar.getAttribute('aria-valuenow')) || 0 : 100;
        var left = note.querySelector('[data-price]'), txt = note.querySelector('.free-shipping-notification__text');
        if (txt) txt.innerHTML = left ? esc(left.textContent.trim()) + ' to free delivery' : 'free delivery is yours.';
        var on = Math.min(20, Math.floor(val / 5)), s = '';
        for (i = 0; i < 20; i++) s += '<i class="' + (i < on ? 'is-on' : '') + '" style="--k:' + i + '"></i>';
        var prog = note.querySelector('.free-shipping-notification__progress');
        if (prog) prog.insertAdjacentHTML('afterend', '<div class="av-meter__b av-meter__b--cart" aria-hidden="true">' + s + '</div>');
      }
      var co = root.querySelectorAll('.cart-items__checkout-button:not([data-av])');
      for (i = 0; i < co.length; i++) {
        co[i].setAttribute('data-av', '1');
        var bt = co[i].querySelector('.button__text');
        if (bt) bt.textContent = 'checkout';
      }
      var rm = root.querySelectorAll('cart-remove-button a');
      for (i = 0; i < rm.length; i++) rm[i].textContent = 'remove';
      var cont = root.querySelector('.cart-items__continue a');
      if (cont) cont.textContent = 'keep looking';
      var tot = root.querySelector('.cart-items__total span:first-child');
      if (tot) tot.textContent = 'subtotal';
      stickyCheckout(root);
    };
    apply();
    if (w.MutationObserver) {
      var tm = 0;
      new MutationObserver(function () { clearTimeout(tm); tm = setTimeout(apply, 60); }).observe(root, { childList: true, subtree: true });
    }
  }
  var coBar = null;
  function stickyCheckout(root) {
    var real = root.querySelector('.cart-items__actions .cart-items__checkout-button');
    var totEl = root.querySelector('.cart-items__total [data-price]');
    if (!real || !w.IntersectionObserver) { if (coBar) coBar.classList.remove('is-on'); return; }
    if (!coBar) {
      coBar = d.createElement('div');
      coBar.className = 'av-sticky av-sticky--co';
      coBar.innerHTML = '<div class="av-sticky__i"><p class="av-m av-sticky__m">subtotal</p><p class="av-sticky__t" data-tot></p></div><button type="button" class="av-btn av-sticky__b" tabindex="-1">checkout</button>';
      d.body.appendChild(coBar);
      coBar.querySelector('button').addEventListener('click', function () {
        var r = d.querySelector('#main-cart-items .cart-items__actions .cart-items__checkout-button');
        if (r) r.click();
      });
    }
    coBar.querySelector('[data-tot]').textContent = totEl ? totEl.textContent.trim() : '';
    if (real.getAttribute('data-av-io')) return;
    real.setAttribute('data-av-io', '1');
    new IntersectionObserver(function (es) {
      var show = !es[0].isIntersecting && es[0].boundingClientRect.top > 0;
      coBar.classList.toggle('is-on', show);
      coBar.setAttribute('aria-hidden', show ? 'false' : 'true');
    }).observe(real);
  }

  /* ---------- wiring ---------- */

  /* hang tags: every product card wears a small tag with the mark, hung on a string. It carries the card's own badge (sale, sold out, new) and swings with the speed of the scroll. */
  var MARK = '<span class="av-lbl"><span>a</span><i></i></span>';
  function tags() {
    var list = d.querySelectorAll('product-card .product-card__media:not([data-av-tag])'), i, m, c, b, txt, dark, tag;
    for (i = 0; i < list.length; i++) {
      m = list[i]; m.setAttribute('data-av-tag', '1');
      c = m.closest('product-card') || m.parentNode;
      b = c.querySelector('.custom-badge') || c.querySelector('.product-card__badge');
      txt = b ? (b.textContent || '').replace(/\s+/g, ' ').trim().toLowerCase() : '';
      dark = !!(b && /sold/.test(b.className + ' ' + txt));
      if (b && txt.length < 22) b.classList.add('av-tagged'); else txt = txt.length < 22 ? txt : '';
      tag = d.createElement('span');
      tag.className = 'av-tag' + (dark ? ' av-tag--dark' : '') + (txt ? '' : ' av-tag--plain');
      tag.setAttribute('aria-hidden', 'true');
      tag.style.setProperty('--f', (0.75 + ((i * 37) % 50) / 100).toFixed(2));
      tag.innerHTML = '<i class="av-tag__s"></i><span class="av-tag__b"><i class="av-tag__h"></i>' + MARK + (txt ? '<span class="av-tag__t"></span>' : '') + '</span>';
      if (txt) tag.querySelector('.av-tag__t').textContent = txt;
      m.appendChild(tag);
    }
  }
  function swing() {
    if (w.__avSw || (w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
    w.__avSw = 1;
    var a = 0, v = 0, last = w.scrollY, lt = 0, run = 0;
    function step(t) {
      var y = w.scrollY, dt = lt ? Math.min(48, t - lt) : 16, vel = (y - last) / dt;
      last = y; lt = t;
      v += Math.max(-2.4, Math.min(2.4, vel)) * 1.5;
      v += -a * 0.06; v *= 0.86; a += v;
      a = Math.max(-26, Math.min(26, a));
      html.style.setProperty('--av-sw', a.toFixed(2) + 'deg');
      if (Math.abs(a) < 0.05 && Math.abs(v) < 0.05 && Math.abs(vel) < 0.01) { run = 0; lt = 0; html.style.setProperty('--av-sw', '0deg'); return; }
      run = requestAnimationFrame(step);
    }
    w.addEventListener('scroll', function () { if (!run) { last = last || w.scrollY; run = requestAnimationFrame(step); } }, { passive: true });
  }
  /* footer: the mark, huge, rising out of the bottom of the page */
  function footBand() {
    var f = d.querySelector('footer.footer') || d.querySelector('.footer') || d.querySelector('footer');
    if (!f || d.querySelector('.av-fband')) return;
    var el = d.createElement('div');
    el.className = 'av-fband';
    el.innerHTML = '<p class="av-m av-fband__l"><span>everything orbits around you</span><span>&copy; ' + new Date().getFullYear() + ' arverna</span></p><a class="av-fband__mk" href="/" aria-label="ARVERNA home">' + MARK + '</a>';
    f.appendChild(el);
  }


  /* the shipping bar: one slow, endless line instead of slides. Messages are joined by the orbit dot. Pauses on hover and touch. */
  function ticker() {
    var bar = d.querySelector('.announcement-bar');
    if (!bar || bar.querySelector('.av-tick')) return;
    var items = bar.querySelectorAll('.announcement-bar__content:not(.splide__slide--clone)'), seen = {}, list = [], i, t, a;
    for (i = 0; i < items.length; i++) {
      t = (items[i].textContent || '').replace(/\s+/g, ' ').trim();
      t = t.replace(/^["'\u201c\u201d\u00ab\u00bb\s]+|["'\u201c\u201d\u00ab\u00bb\s]+$/g, '');
      a = items[i].querySelector('a[href]');
      if (t && !seen[t]) { seen[t] = 1; list.push({ t: t, h: a ? a.getAttribute('href') : '' }); }
    }
    if (!list.length) return;
    var one = '', k, n = Math.max(2, Math.ceil(6 / list.length));
    for (k = 0; k < n; k++) for (i = 0; i < list.length; i++) one += '<span class="av-tick__i" dir="auto">' + (list[i].h ? '<a tabindex="-1" href="' + esc(list[i].h) + '">' : '') + esc(list[i].t) + (list[i].h ? '</a>' : '') + '</span><span class="av-tick__s"></span>';
    var box = d.createElement('div');
    /* Arabic and Hebrew lines travel left to right, so each sentence arrives from its start */
    box.className = 'av-tick' + (/[\u0590-\u08ff]/.test(list.map(function (x) { return x.t; }).join('')) ? ' av-tick--rtl' : '');
    box.innerHTML = '<p class="visually-hidden">' + esc(list.map(function (x) { return x.t; }).join(' / ')) + '</p><div class="av-tick__t" aria-hidden="true"><div class="av-tick__h">' + one + '</div><div class="av-tick__h">' + one + '</div></div>';
    var inner = bar.querySelector('.announcement-bar__inner');
    (inner ? inner.parentNode : bar).insertBefore(box, inner || null);
    bar.classList.add('av-ticked');
    var h = box.querySelector('.av-tick__h');
    box.style.setProperty('--d', Math.max(18, Math.round(h.scrollWidth / 42)) + 's');
  }

  function start() {
    boot('icons', icons);
    boot('ticker', ticker);
    boot('tags', tags);
    boot('swing', swing);
    boot('foot', footBand);
    boot('menu', menu);
    boot('sizes', sizes);
    boot('buy', function () { buyButtons(d); quick(d); });
    boot('sticky', sticky);
    var pb = function () { html.style.setProperty('--av-pbar', (d.getElementById('PBarNextFrame') ? 64 : 0) + 'px'); };
    pb();
    setTimeout(pb, 1500);
    setTimeout(pb, 4000);
    boot('cart', cartPage);
    if (w.MutationObserver) {
      var t = 0;
      new MutationObserver(function () { clearTimeout(t); t = setTimeout(function () { boot('buy', function () { buyButtons(d); quick(d); }); boot('icons', icons); boot('sizes', sizes); boot('tags', tags); }, 150); }).observe(d.body, { childList: true, subtree: true });
    }
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && bag && !bag.hidden) closeBag(); });
  }
  boot('intercept', intercept);
  w.AVBag = { open: openBag, close: closeBag, count: count };
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', start); else start();
})();

/* 能华机电站群 · 交互脚本（轮播 / 选项卡 / 筛选 / 咨询浮窗 / 表单） */
(function () {
  'use strict';

  // 1. 页眉滚动阴影
  var hd = document.querySelector('.hd');
  if (hd) {
    var onScroll = function () { hd.classList.toggle('scrolled', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // 2. 移动端导航（无障碍：aria-expanded / Esc / 点击外部 / 点击菜单项关闭）
  var burger = document.querySelector('.burger');
  var nav = document.querySelector('.nav');
  if (burger && nav) {
    var setNav = function (open) {
      nav.classList.toggle('open', open);
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      var label = burger.getAttribute('data-label');
      if (label) burger.setAttribute('aria-label', open ? (label === 'en' ? 'Close menu' : '关闭菜单') : (label === 'en' ? 'Open menu' : '菜单'));
    };
    burger.addEventListener('click', function (e) {
      e.stopPropagation();
      setNav(!nav.classList.contains('open'));
    });
    nav.addEventListener('click', function (e) {
      var a = e.target && e.target.closest ? e.target.closest('a') : null;
      if (a) setNav(false);
    });
    document.addEventListener('click', function (e) {
      if (nav.classList.contains('open') && !nav.contains(e.target) && !burger.contains(e.target)) setNav(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { setNav(false); burger.focus(); }
    });
    window.addEventListener('resize', function () { if (window.innerWidth > 980 && nav.classList.contains('open')) setNav(false); });
  }

  // 3. 首页 Hero 轮播
  var hero = document.querySelector('.hero');
  if (hero) {
    var slides = Array.prototype.slice.call(hero.querySelectorAll('.hero-slide'));
    var dots = Array.prototype.slice.call(hero.querySelectorAll('.hero-dots button'));
    var cur = 0, timer = null, DUR = 6000;
    var go = function (i) {
      if (!slides.length) return;
      cur = (i + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.classList.toggle('on', k === cur); });
      dots.forEach(function (d, k) { d.classList.toggle('on', k === cur); });
    };
    var play = function () { stop(); if (slides.length > 1) timer = setInterval(function () { go(cur + 1); }, DUR); };
    var stop = function () { if (timer) { clearInterval(timer); timer = null; } };
    dots.forEach(function (d, k) { d.addEventListener('click', function () { go(k); play(); }); });
    var prev = hero.querySelector('.hero-arr.prev'), next = hero.querySelector('.hero-arr.next');
    if (prev) prev.addEventListener('click', function () { go(cur - 1); play(); });
    if (next) next.addEventListener('click', function () { go(cur + 1); play(); });
    hero.addEventListener('mouseenter', stop);
    hero.addEventListener('mouseleave', play);
    // 触摸滑动
    var tx = null;
    hero.addEventListener('touchstart', function (e) { tx = e.touches[0].clientX; stop(); }, { passive: true });
    hero.addEventListener('touchend', function (e) {
      if (tx === null) return;
      var dx = e.changedTouches[0].clientX - tx;
      if (Math.abs(dx) > 40) go(cur + (dx < 0 ? 1 : -1));
      tx = null; play();
    }, { passive: true });
    go(0); play();
  }

  // 4. 产品图库缩略图
  document.querySelectorAll('.gal').forEach(function (gal) {
    var main = gal.querySelector('.gal-main img');
    var thumbs = Array.prototype.slice.call(gal.querySelectorAll('.gal-thumbs button'));
    thumbs.forEach(function (b, k) {
      b.addEventListener('click', function () {
        if (!main || !b.dataset.src) return;
        main.src = b.dataset.src;
        main.alt = b.dataset.alt || main.alt;
        thumbs.forEach(function (x) { x.classList.toggle('on', x === b); });
      });
    });
    // 详情页主图放大：新窗口打开原图
    var zoomBtn = gal.querySelector('.gal-zoom');
    if (zoomBtn && main) zoomBtn.addEventListener('click', function () { window.open(main.src, '_blank'); });
  });

  // 5. 选项卡（产品描述 / 卓越优势 / 技术参数）
  document.querySelectorAll('[data-tabs]').forEach(function (box) {
    var btns = Array.prototype.slice.call(box.querySelectorAll('.tab-hd button'));
    var panes = Array.prototype.slice.call(box.querySelectorAll('.tab-pane'));
    btns.forEach(function (b, k) {
      b.addEventListener('click', function () {
        btns.forEach(function (x, j) { x.classList.toggle('on', j === k); x.setAttribute('aria-selected', j === k ? 'true' : 'false'); });
        panes.forEach(function (p, j) { p.classList.toggle('on', j === k); });
      });
    });
  });

  // 6. 通用筛选（新闻分类 / FAQ 分类）：data-filter-group
  document.querySelectorAll('[data-filter-group]').forEach(function (grp) {
    var pills = Array.prototype.slice.call(grp.querySelectorAll('.pill'));
    var items = Array.prototype.slice.call(document.querySelectorAll('[data-cat-item]'));
    var empty = document.querySelector('.nempty');
    var apply = function (cat) {
      var shown = 0;
      items.forEach(function (el) {
        var ok = (cat === 'all') || el.getAttribute('data-cat-item') === cat;
        el.classList.toggle('hide', !ok);
        if (ok) shown++;
      });
      if (empty) empty.style.display = shown ? 'none' : 'block';
      pills.forEach(function (p) { p.classList.toggle('on', p.getAttribute('data-cat') === cat); });
    };
    pills.forEach(function (p) {
      p.addEventListener('click', function (e) {
        if (p.tagName === 'A' && p.getAttribute('href') && p.getAttribute('href').indexOf('#') === 0) e.preventDefault();
        apply(p.getAttribute('data-cat'));
        try { history.replaceState(null, '', p.getAttribute('data-cat') === 'all' ? location.pathname : '?cat=' + encodeURIComponent(p.getAttribute('data-cat'))); } catch (err) {}
      });
    });
    var q = new URLSearchParams(location.search).get('cat');
    if (q) {
      var hit = pills.filter(function (p) { return p.getAttribute('data-cat') === q; });
      if (hit.length) { apply(q); return; }
    }
    if (pills.length) apply(pills[0].getAttribute('data-cat'));
  });

  // 7. 右侧咨询浮窗
  var fab = document.querySelector('.fab');
  if (fab) {
    var fb = fab.querySelector('.fab-btn');
    if (fb) fb.addEventListener('click', function (e) { e.stopPropagation(); fab.classList.toggle('open'); });
    document.addEventListener('click', function (e) { if (!fab.contains(e.target)) fab.classList.remove('open'); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') fab.classList.remove('open'); });
  }

  // 8. 询价表单：静态站无后端，组织为邮件正文并打开默认邮件客户端
  var form = document.querySelector('form.cform-el');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var fd = new FormData(form);
      var get = function (k) { return (fd.get(k) || '').toString().trim(); };
      var subject = get('subject') || ('官网询价 · ' + get('product'));
      var lines = [
        '姓名 / Name：' + get('name'),
        '电话 / Tel：' + (get('tel') || get('phone')),
        '邮箱 / Email：' + get('email'),
        '公司 / Company：' + get('company'),
        '产品 / Product：' + get('product'),
        '需求 / Message：' + get('message')
      ];
      var href = 'mailto:' + form.dataset.mail + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
      window.location.href = href;
      var ok = form.querySelector('.ok');
      if (ok) { ok.style.display = 'block'; }
    });
  }
})();
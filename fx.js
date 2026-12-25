// 화면에 들어오면 떠오르기, 여섯 남자 넘기기
(function () {
  var seen = new IntersectionObserver(function (list) {
    list.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add('in'); seen.unobserve(e.target); }
    });
  }, { rootMargin: '0px 0px -12% 0px' });
  document.querySelectorAll('[data-up]').forEach(function (el) { seen.observe(el); });

  // 큰 문장: 낱말이 하나씩 진해진다
  var words = document.querySelector('.words');
  if (words) {
    var parts = window.Intl && Intl.Segmenter
      ? Array.from(new Intl.Segmenter(document.documentElement.lang, { granularity: 'word' }).segment(words.textContent), function (x) { return x.segment; })
      : words.textContent.split(/(\s+)/);
    // 띄어쓰기 단위로 묶는다(띄어쓰기가 없는 일본어 · 중국어는 낱말 단위)
    if (!/^(ja|zh)/.test(document.documentElement.lang)) parts = words.textContent.split(/(\s+)/);
    words.textContent = '';
    parts.forEach(function (p) {
      if (!p.trim()) { words.appendChild(document.createTextNode(p)); return; }
      var s = document.createElement('span'); s.textContent = p; words.appendChild(s);
    });
    var spans = words.querySelectorAll('span'), busy = false;
    var paint = function () {
      busy = false;
      var r = words.getBoundingClientRect(), h = window.innerHeight;
      var k = Math.max(0, Math.min(1, (h * 0.85 - r.top) / (r.height + h * 0.3)));
      spans.forEach(function (s, i) { s.classList.toggle('on', i < k * spans.length); });
    };
    addEventListener('scroll', function () { if (!busy) { busy = true; requestAnimationFrame(paint); } }, { passive: true });
    paint();
  }

  var cast = document.querySelector('.cast');
  if (!cast) return;
  var panels = cast.querySelectorAll('.panel'), tabs = cast.querySelectorAll('[role=tab]'), now = 0;
  function show(i) {
    now = (i + panels.length) % panels.length;
    panels.forEach(function (p, n) { p.classList.toggle('on', n === now); p.setAttribute('aria-hidden', n !== now); });
    tabs.forEach(function (t, n) { t.setAttribute('aria-selected', n === now); t.tabIndex = n === now ? 0 : -1; });
  }
  tabs.forEach(function (t, n) {
    t.addEventListener('click', function () { show(n); });
    t.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (d) { e.preventDefault(); show(now + d); tabs[now].focus(); }
    });
  });
  var x = null, box = cast.querySelector('.panels');
  box.addEventListener('touchstart', function (e) { x = e.touches[0].clientX; }, { passive: true });
  box.addEventListener('touchend', function (e) {
    if (x === null) return;
    var d = e.changedTouches[0].clientX - x; x = null;
    if (Math.abs(d) > 48) show(now + (d < 0 ? 1 : -1));
  }, { passive: true });
  show(0);
})();

/* ================= 홈 실시간 검색 드롭다운 (v15) =================
   data/guides.json·tours.json·city_hubs.json 색인을 그대로 써서
   입력하는 순간 가이드·투어·도시를 같이 찾아 준다. */
(function () {
  function boot() {
  var form = document.getElementById('searchForm');
  if (!form) return;
  var q = document.getElementById('q');
  var box = document.getElementById('sdrop');
  var dataEl = document.getElementById('tpSearch');
  if (!q || !box || !dataEl) return;

  var IDX = [];
  try { IDX = JSON.parse(dataEl.textContent || '[]'); } catch (e) { return; }
  if (!IDX.length) return;
  var RANK = { '가이드': 0, '도시': 1, '투어': 2 };
  var items = [];
  var sel = -1;

  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }
  function place() {
    var r = form.getBoundingClientRect();
    box.style.left = Math.round(r.left) + 'px';
    box.style.width = Math.round(Math.min(r.width, 680)) + 'px';
    box.style.top = Math.round(r.bottom + 6) + 'px';
  }
  function hide() {
    box.classList.remove('on');
    box.hidden = true;
    sel = -1;
  }
  function render(s) {
    var disp = (q.value || '').trim() || s;
    var html = '<div class="sd-h"><b>' + items.length + '개 결과</b><span class="sd-hint">↑↓ 이동 · Enter 열기</span></div>';
    items.forEach(function (it, i) {
      var kc = it.k === '투어' ? 'k-tour' : (it.k === '도시' ? 'k-city' : '');
      html += '<a class="sd-item' + (i === sel ? ' on' : '') + '" role="option" href="' + esc(it.u) + '" data-i="' + i + '">' +
        '<span class="sd-k ' + kc + '">' + esc(it.k) + '</span>' +
        '<span><span class="sd-t">' + esc(it.t) + '</span><span class="sd-m">' + esc(it.m) + '</span></span></a>';
    });
    html += '<a class="sd-all" href="guides/?q=' + encodeURIComponent(disp) + '">가이드 전체에서 “' + esc(disp) + '” 더 찾기 →</a>';
    box.innerHTML = html;
  }
  function search() {
    var s = (q.value || '').trim().toLowerCase();
    if (!s) { hide(); return; }
    var toks = s.split(/\s+/).filter(Boolean);
    var found = IDX.filter(function (it) {
      var hay = it.q || '';
      return toks.every(function (t) { return hay.indexOf(t) > -1; });
    });
    found.sort(function (a, b) {
      var ra = RANK[a.k] == null ? 9 : RANK[a.k];
      var rb = RANK[b.k] == null ? 9 : RANK[b.k];
      if (ra !== rb) return ra - rb;
      var ta = (a.t || '').toLowerCase().indexOf(toks[0]) === 0 ? 0 : 1;
      var tb = (b.t || '').toLowerCase().indexOf(toks[0]) === 0 ? 0 : 1;
      return ta - tb;
    });
    items = found.slice(0, 7);
    sel = -1;
    if (!items.length) {
      box.innerHTML = '<div class="sd-empty">“' + esc(s) + '”에 맞는 가이드·투어가 없습니다.  예: 오사카 · eSIM · 우기 · 패스</div>';
      place();
      box.hidden = false;
      box.classList.add('on');
      return;
    }
    render(s);
    place();
    box.hidden = false;
    box.classList.add('on');
  }

  q.addEventListener('input', search);
  q.addEventListener('focus', function () { if (q.value.trim()) search(); });
  q.addEventListener('keydown', function (e) {
    if (box.hidden || !items.length) return;
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault();
      sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length;
      render(q.value.trim().toLowerCase());
      return;
    }
    if (e.key === 'Enter' && sel > -1) {
      e.preventDefault();
      window.location.href = items[sel].u;
      return;
    }
    if (e.key === 'Escape') hide();
  });
  box.addEventListener('click', function (e) {
    var a = e.target.closest('.sd-item, .sd-all');
    if (a) hide();
  });
  document.addEventListener('click', function (e) {
    if (!box.hidden && !form.contains(e.target) && !box.contains(e.target)) hide();
  });
  window.addEventListener('scroll', function () { if (!box.hidden) place(); }, { passive: true });
  window.addEventListener('resize', function () { if (!box.hidden) place(); });
  /* 데이터를 늦게 받은 경우 이미 입력된 검색어로 결과를 바로 보여 준다 */
  if ((q.value || '').trim()) search();
  }
  /* v50: 검색 색인은 검색창을 건드릴 때(또는 유휴 시간) 받는다 */
  if (window.tpLazy) {
    window.tpLazy(['tpSearch'], boot, { on: ['focusin:#q', 'pointerdown:#q'], idle: 1800 });
  } else boot();
})();


const state = { scope: 'all', type: 'all', notip: false, korean: false, noshop: false, premium: false, privateOnly: false, sort: 'recommend', query: '' };

const COUNTRIES = ['kr', 'jp', 'vn', 'th', 'tw', 'sg', 'hk', 'eu', 'us', 'oc', 'cn', 'gu'];
const SCOPE_GROUPS = { sea: ['vn', 'th', 'sg'], eu_us: ['eu', 'us', 'oc'] };
const SCOPE_LABEL = {
  all: '전체', kr: '국내 (서울·경주·제주·부산·강원)', jp: '일본', vn: '베트남', th: '태국', tw: '대만', sg: '싱가포르', hk: '홍콩', eu: '유럽', us: '미주·하와이',
  oc: '대양주', cn: '중국', gu: '괌·사이판',
  seoul: '서울·근교', gyeongju: '경주', busan: '부산', gangwon: '강원', singapore: '싱가포르', hongkong: '홍콩·침사추이',
  sea: '동남아', eu_us: '유럽·미주',
  jeju: '제주', ulleung: '울릉도·독도',
  osaka: '오사카·교토', tokyo: '도쿄', fukuoka: '후쿠오카·규슈', sapporo: '삿포로·홋카이도',
  danang: '다낭', nhatrang: '나트랑·달랏', vietnam_golf: '다낭·푸꾸옥 골프', bangkok: '방콕·파타야',
  taipei: '타이베이', italy: '이탈리아·스위스', eu_west: '서유럽 4개국', eu_iberia: '스페인·포르투갈',
  us_east: '미동부·캐나다', us_west: '미서부', hawaii: '하와이', oceania: '호주·뉴질랜드',
  zhangjiajie: '장가계·원가계', guam: '괌·사이판',
  paris: '파리', london: '런던', rome: '로마', barcelona: '바르셀로나'
};

let toastTimer = null;
function openFolds(el) {
  var d = el && el.closest ? el.closest('details') : null;
  while (d) { d.open = true; d = d.parentElement ? d.parentElement.closest('details') : null; }
  /* v22: 모바일 접기([data-mf]) 안쪽으로 이동할 때도 자동으로 펼칩니다 */
  var f = el && el.closest ? el.closest('[data-mf]') : null;
  while (f) {
    if (!f.classList.contains('mf-open')) { f.classList.add('mf-open'); mfApply(f); }
    f = f.parentElement ? f.parentElement.closest('[data-mf]') : null;
  }
}

/* ================= v22: 모바일 접기 — [data-mf] 컨테이너는 폰에서 앞 n개만 보여줍니다 ================= */
var MF_MQ = window.matchMedia ? window.matchMedia('(max-width:768px)') : { matches: false };
function mfItems(box) {
  return Array.prototype.filter.call(box.children, function (k) {
    return k.tagName !== 'SCRIPT' && k.tagName !== 'NOSCRIPT' && !k.classList.contains('mf-more');
  });
}
function mfApply(box) {
  var n = parseInt(box.getAttribute('data-mf'), 10);
  if (isNaN(n) || n < 0) n = 3;
  var items = mfItems(box);
  var btn = box.nextElementSibling;
  if (!btn || !btn.classList || !btn.classList.contains('mf-more')) {
    btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'mf-more';
    btn.innerHTML = '<span class="t"></span><svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg>';
    btn.addEventListener('click', function () {
      var open = box.classList.toggle('mf-open');
      mfApply(box);
      if (!open) {
        var head = document.querySelector('.site-head');
        var off = (head ? head.offsetHeight : 0) + 8;
        var top = box.getBoundingClientRect().top + window.scrollY - off;
        if (window.scrollY > top) window.scrollTo({ top: Math.max(top, 0), behavior: 'smooth' });
      }
    });
    box.parentNode.insertBefore(btn, box.nextSibling);
  }
  var mobile = MF_MQ.matches;
  var open = box.classList.contains('mf-open');
  var rest = Math.max(0, items.length - n);
  if (!mobile || rest === 0) {
    items.forEach(function (k) { k.classList.remove('mf-hide'); });
    btn.hidden = true;
    return;
  }
  items.forEach(function (k, i) { k.classList.toggle('mf-hide', !open && i >= n); });
  btn.hidden = false;
  btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  var base = box.getAttribute('data-mf-label') || '더 보기';
  var text = open ? '접기'
    : (box.hasAttribute('data-mf-exact') ? base : base + ' (' + rest + (box.getAttribute('data-mf-unit') || '개') + ')');
  var t = btn.querySelector('.t');
  if (t) t.textContent = text;
}
function mfApplyAll() {
  var boxes = document.querySelectorAll('[data-mf]');
  for (var i = 0; i < boxes.length; i++) mfApply(boxes[i]);
}

function toast(msg) {
  const t = document.querySelector('[data-toast]');
  if (!t) return;
  t.textContent = msg;
  t.classList.add('on');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => t.classList.remove('on'), 2200);
}

function scopeMatch(card) {
  if (state.scope === 'all') return true;
  if (SCOPE_GROUPS[state.scope]) return SCOPE_GROUPS[state.scope].includes(card.dataset.country);
  if (COUNTRIES.includes(state.scope)) return card.dataset.country === state.scope;
  return card.dataset.city === state.scope;
}

function applyFilters() {
  const key = state.sort;
  const cmp = (a, b) => {
    if (key === 'price-asc') return Number(a.dataset.price) - Number(b.dataset.price);
    if (key === 'price-desc') return Number(b.dataset.price) - Number(a.dataset.price);
    if (key === 'cancel') return Number(b.dataset.cancel) - Number(a.dataset.cancel);
    if (key === 'fee') return (Number(b.dataset.fee) - Number(a.dataset.fee)) || (Number(a.dataset.price) - Number(b.dataset.price));
    return Number(a.dataset.order) - Number(b.dataset.order);
  };
  const q = state.query.trim().toLowerCase();

  const shownById = {};
  document.querySelectorAll('.pcard').forEach((c) => {
    let show = scopeMatch(c);
    if (show && state.type !== 'all') show = c.dataset.type === state.type;
    if (show && state.notip) show = c.dataset.notip === '1';
    if (show && state.noshop) show = c.dataset.noshop === '1';
    if (show && state.premium) show = c.dataset.premium === '1';
    if (show && state.korean) show = c.dataset.korean === '1';
    if (show && state.privateOnly) show = c.dataset.private === '1';
    if (show && q) show = (c.dataset.search || '').includes(q);
    c.hidden = !show;
    shownById[c.dataset.id] = show;
  });

  document.querySelectorAll('table.compare tbody tr').forEach((tr) => {
    const show = shownById[tr.dataset.id] === true;
    tr.hidden = !show;
    tr.style.display = show ? '' : 'none';
  });

  document.querySelectorAll('section.city').forEach((section) => {
    const grid = section.querySelector('.pgrid');
    if (!grid) return;
    const body = section.querySelector('table.compare tbody');   /* v75: 비교표는 지연 조각 — 아직 없을 수 있다 */
    const cards = [...grid.children].sort(cmp);
    cards.forEach((c) => grid.appendChild(c));

    if (body) {
      const rowMap = {};
      [...body.children].forEach((tr) => { rowMap[tr.dataset.id] = tr; });
      cards.forEach((c) => { const tr = rowMap[c.dataset.id]; if (tr) body.appendChild(tr); });
    }

    const shown = cards.filter((c) => c.classList.contains('pcard') && !c.hidden).length;
    section.hidden = shown === 0;
  });

  /* v22: 기본 상태에서는 '그 밖의 지역'을 접어 두고, 검색·필터가 걸렸을 때만 자동으로 펼칩니다. */
  const moreBox = document.getElementById('more-regions');
  const filtering = state.scope !== 'all' || state.type !== 'all' || !!state.query.trim()
    || state.notip || state.noshop || state.premium || state.korean || state.privateOnly;
  if (moreBox) {
    const anyShown = [...moreBox.querySelectorAll('section.city')].some((s) => !s.hidden);
    if ((filtering || !MF_MQ.matches) && anyShown) {
      moreBox.open = true;
      moreBox.dataset.autoOpen = '1';
    } else if (!filtering && MF_MQ.matches && moreBox.dataset.autoOpen === '1') {
      moreBox.open = false;
      delete moreBox.dataset.autoOpen;
    }
  }

  /* v22: 필터·검색 중에는 접힌 카드가 결과를 가리지 않도록 모바일 접기를 펼쳐 둡니다. */
  const cityFold = document.getElementById('sections');
  if (cityFold && cityFold.hasAttribute('data-mf')) {
    if (filtering) {
      cityFold.classList.add('mf-open');
      cityFold.dataset.mfAuto = '1';
    } else if (cityFold.dataset.mfAuto === '1') {
      cityFold.classList.remove('mf-open');
      delete cityFold.dataset.mfAuto;
    }
  }
  if (typeof mfApplyAll === 'function') mfApplyAll();

  const total = [...document.querySelectorAll('.pcard')].filter((c) => !c.hidden).length;
  const label = document.querySelector('[data-count-label]');
  if (label) label.textContent = total + '개 상품' + (state.query ? ` · ‘${state.query}’ 검색` : '');

  const empty = document.getElementById('noResult');
  if (total === 0) {
    if (!empty) {
      const box = document.createElement('div');
      box.id = 'noResult';
      box.className = 'soon-strip';
      box.innerHTML = '<h3>조건에 맞는 상품이 없습니다</h3><p>검색어나 필터를 조금 넓혀보세요. 전체 138개 상품 중에서 다시 찾아드릴게요.</p>'
        + (state.query ? '<a class="soon-link" href="guides/?q=' + encodeURIComponent(state.query) + '">가이드 전체에서 “' + state.query.replace(/[<>&"]/g, '') + '” 찾기 →</a>' : '');
      document.getElementById('sections').prepend(box);
    }
  } else if (empty) {
    empty.remove();
  }
}

function scrollToSection(id) {
  const el = document.getElementById(id);
  if (!el) return;
  openFolds(el);
  const head = document.querySelector('.site-head');
  const off = (head ? head.offsetHeight : 0) + 8;
  const top = el.getBoundingClientRect().top + window.scrollY - off;
  window.scrollTo({ top: Math.max(top, 0), behavior: 'smooth' });
}

function scrollToResults(scope) {
  const city = SCOPE_LABEL[scope] && !COUNTRIES.includes(scope) ? document.getElementById(scope) : null;
  if (city && !city.hidden) {
    openFolds(city);
    const head = document.querySelector('.site-head');
    const tabs = document.getElementById('ctabs');
    const off = (head ? head.offsetHeight : 0) + (tabs ? tabs.offsetHeight : 0) + 10;
    const top = city.getBoundingClientRect().top + window.scrollY - off;
    window.scrollTo({ top: Math.max(top, 0), behavior: 'smooth' });
    return;
  }
  const head = document.querySelector('.site-head');
  scrollToSection('regions');
}

function setScope(scope) {
  state.scope = scope;
  document.querySelectorAll('.ctab').forEach((b) => b.setAttribute('aria-selected', String(b.dataset.scope === scope)));
  document.querySelectorAll('.qn[data-quick-scope]').forEach((b) => {
    if (b.dataset.quickScope === scope) b.classList.add('on'); else b.classList.remove('on');
  });
  const bar = document.querySelector('.citybar');
  if (bar) {
    if (COUNTRIES.includes(scope)) bar.dataset.scope = scope;
    else if (SCOPE_GROUPS[scope] || scope === 'all') bar.dataset.scope = 'all';
    else {
      const chip = document.querySelector('.cchip[data-city="' + scope + '"]');
      bar.dataset.scope = chip ? chip.dataset.country : 'all';
    }
  }
  document.querySelectorAll('.cchip').forEach((c) => {
    const on = (scope !== 'all' && !COUNTRIES.includes(scope) && !SCOPE_GROUPS[scope] && c.dataset.city === scope);
    if (on) c.setAttribute('aria-current', 'true'); else c.removeAttribute('aria-current');
  });
  const sel = document.getElementById('q-city');
  if (sel && sel.value !== scope && Object.prototype.hasOwnProperty.call(SCOPE_LABEL, scope) && !SCOPE_GROUPS[scope]) sel.value = scope;
  applyFilters();
}

function scrollToFirstCity() {
  const head = document.querySelector('.site-head');
  const tabs = document.getElementById('ctabs');
  const off = (head ? head.offsetHeight : 0) + (tabs ? tabs.offsetHeight : 0) + 10;
  const city = [...document.querySelectorAll('section.city')].find((s) => !s.hidden);
  if (city) {
    const top = city.getBoundingClientRect().top + window.scrollY - off;
    window.scrollTo({ top: Math.max(top, 0), behavior: 'smooth' });
  } else {
    scrollToSection('regions');
  }
}

document.addEventListener('click', (e) => {
  const tab = e.target.closest('.ctab');
  if (tab) {
    e.preventDefault();
    setScope(tab.dataset.scope);
    scrollToFirstCity();
    return;
  }

  const quick = e.target.closest('.qn[data-quick-scope]');
  if (quick) {
    e.preventDefault();
    setScope(quick.dataset.quickScope);
    scrollToFirstCity();
    return;
  }

  const chip = e.target.closest('.cchip');
  if (chip) {
    e.preventDefault();
    setScope(chip.dataset.city);
    scrollToResults(chip.dataset.city);
    return;
  }

  const typeChip = e.target.closest('.type-chip');
  if (typeChip) {
    state.type = typeChip.dataset.type;
    document.querySelectorAll('.type-chip').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.type === state.type)));
    applyFilters();
    return;
  }

  const fchip = e.target.closest('.chip[data-filter]');
  if (fchip) {
    const f = fchip.dataset.filter;
    const key = f === 'notip' ? 'notip' : f === 'noshop' ? 'noshop' : f === 'premium' ? 'premium'
      : f === 'korean' ? 'korean' : 'privateOnly';
    state[key] = !state[key];
    fchip.setAttribute('aria-pressed', String(state[key]));
    applyFilters();
    return;
  }

  const promo = e.target.closest('[data-open-cmp]');
  if (promo) {
    const det = document.querySelector('#' + promo.dataset.openCmp + ' details.cmp');
    if (det) {
      det.open = true;
      det.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  }
});

document.addEventListener('change', (e) => {
  if (e.target && e.target.id === 'sort') {
    state.sort = e.target.value;
    applyFilters();
  }
  if (e.target && e.target.id === 'q-city') {
    setScope(e.target.value);
    scrollToResults(e.target.value);
  }
});

/* 접어 둔 지역 <details> — 해시 링크로 들어와도 내용이 보이게
   v49: 화면 밖 섹션을 나중에 그리면서(#sections 등) 앞 블록 높이가 바뀌어
   해시 목표가 밀리는 문제 보정. 사용자가 직접 스크롤하면 손대지 않는다. */
(function () {
  var userMoved = false, timers = [];
  function markMoved() { userMoved = true; }
  ['wheel', 'touchmove', 'keydown'].forEach(function (ev) {
    window.addEventListener(ev, markMoved, { passive: true });
  });
  function alignNow(t) {
    if (userMoved || !t) return;
    var r = t.getBoundingClientRect();
    var hd = document.querySelector('.site-head');
    var want = r.top + window.scrollY - ((hd ? hd.offsetHeight : 0) + 10);
    var delta = want - window.scrollY;
    if (r.top < -8 || r.top > 120 || Math.abs(delta) > 40) {
      window.scrollTo({ top: Math.max(want, 0), behavior: 'instant' });
    }
  }
  function openHash() {
    if (!location.hash || location.hash.length < 2) return;
    var t = document.getElementById(location.hash.slice(1));
    if (!t) return;
    userMoved = false;
    openFolds(t);
    timers.forEach(clearTimeout);
    timers = [80, 350, 900, 1600].map(function (ms) {
      return setTimeout(function () { alignNow(t); }, ms);
    });
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a) return;
    var id = a.getAttribute('href').slice(1);
    if (!id) return;
    var t = document.getElementById(id);
    if (t) openFolds(t);
    userMoved = false;
    timers.forEach(clearTimeout);
    timers = [120, 450, 1000, 1700].map(function (ms) {
      return setTimeout(function () { alignNow(t); }, ms);
    });
  });
  window.addEventListener('hashchange', openHash);
  openHash();
})();

const searchForm = document.getElementById('searchForm');
if (searchForm) {
  searchForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const q = document.getElementById('q');
    state.query = q ? q.value : '';
    const city = document.getElementById('q-city');
    if (city) { state.scope = city.value; setScope(city.value); }
    applyFilters();
    scrollToSection('regions');
  });
  const qInput = document.getElementById('q');
  if (qInput) {
    qInput.addEventListener('input', () => {
      state.query = qInput.value;
      applyFilters();
    });
  }
}

/* ================= 추천 코스 선택 ================= */
(function () {
  const picks = document.querySelectorAll('.pick');
  if (!picks.length) return;
  const chips = document.querySelectorAll('.pick-idx .pidx');
  const strip = document.querySelector('.picker');
  // v62: 모바일 칩 줄과 큰 카드의 선택 상태를 한 곳에서 맞춘다
  function select(id) {
    picks.forEach(function (p) { p.setAttribute('aria-selected', String(p.dataset.course === id)); });
    chips.forEach(function (c) { c.setAttribute('aria-current', String(c.dataset.course === id)); });
    document.querySelectorAll('.panel').forEach(function (p) {
      const on = p.id === 'course-' + id;
      p.classList.toggle('active', on);
      if (on) { p.removeAttribute('hidden'); } else { p.setAttribute('hidden', ''); }
    });
  }
  picks.forEach(function (pick) {
    pick.addEventListener('click', function () { select(pick.dataset.course); });
  });
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      select(chip.dataset.course);
      const pick = document.getElementById('cpick-' + chip.dataset.course);
      if (pick && strip) {
        strip.scrollTo({ left: Math.max(0, pick.offsetLeft - 8), behavior: 'smooth' });
      }
    });
  });
})();

/* ================= 헤더 · 내비 상태 ================= */
(function () {
  const head = document.getElementById('siteHead');
  const onScroll = function () {
    if (head) head.classList.toggle('stuck', window.scrollY > 8);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  const links = document.querySelectorAll('.nav a[data-nav]');
  const map = {};
  links.forEach(function (a) { map[a.dataset.nav] = a; });
  const targets = ['planner', 'courses', 'regions', 'essentials', 'alert', 'howto', 'faq'];
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        links.forEach(function (a) { a.classList.remove('on'); });
        const cur = map[en.target.id];
        if (cur) cur.classList.add('on');
      });
    }, { rootMargin: '-45% 0px -50% 0px', threshold: 0 });
    targets.forEach(function (id) {
      const el = document.getElementById(id);
      if (el) io.observe(el);
    });
  }
})();

/* ================= 특가·땡처리 알림 신청 (Formspree) ================= */
(function () {
  const FORM_ENDPOINT = 'https://formspree.io/f/xwlolrod';
  const form = document.getElementById('alertForm');
  if (!form) return;
  const msg = document.getElementById('af-msg');
  const btn = form.querySelector('button[type="submit"]');
  const emailEl = document.getElementById('af-email');
  const consentEl = document.getElementById('af-consent');
  const EMAIL_RE = /^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i;

  function show(text, kind) {
    if (!msg) return;
    msg.textContent = text || '';
    msg.className = 'af-msg' + (kind ? ' ' + kind : '');
  }
  function idle() {
    btn.disabled = false;
    btn.textContent = '특가 알림 신청하기';
  }

  form.addEventListener('submit', async function (e) {
    e.preventDefault();
    const data = new FormData(form);
    const email = String(data.get('email') || '').trim();
    if (!EMAIL_RE.test(email)) {
      show('이메일 주소를 다시 확인해 주세요.', 'err');
      if (emailEl) emailEl.focus();
      return;
    }
    if (!consentEl || !consentEl.checked) {
      show('광고성 정보 수신 동의에 체크해 주세요.', 'err');
      if (consentEl) consentEl.focus();
      return;
    }
    if (data.get('_gotcha')) return;

    btn.disabled = true;
    btn.textContent = '접수 중…';
    show('', '');
    const payload = {
      email: email,
      name: String(data.get('name') || '').trim(),
      dest: String(data.get('dest') || ''),
      budget: String(data.get('budget') || ''),
      period: String(data.get('period') || '').trim() || '상관없음',
      consent: '동의 (광고성 정보 수신 체크)',
      page: location.href,
      _gotcha: ''
    };
    try {
      const res = await fetch(FORM_ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(payload)
      });
      const out = await res.json().catch(function () { return {}; });
      if (!res.ok || out.ok === false || out.ok === 'false') {
        const reason = (out.errors && out.errors[0] && out.errors[0].message) || ('HTTP ' + res.status);
        throw new Error(reason);
      }
      form.reset();
      btn.textContent = '신청 완료';
      show('신청이 접수됐어요. ' + email + ' 로 조건에 맞는 특가가 뜨면 알려드릴게요.', 'ok');
      toast('특가 알림 신청이 접수됐어요!');
      setTimeout(idle, 5000);
    } catch (err) {
      idle();
      show('접수에 실패했어요. 잠시 후 다시 시도해 주세요. (' + err.message + ')', 'err');
    }
  });
})();

/* ================= 예산 계산기 ================= */
(function () {
  function boot() {
  var body = document.getElementById('plBody');
  var tpEl = document.getElementById('tpData');
  var planEl = document.getElementById('plansData');
  if (!body || !tpEl || !planEl) return;

  var TP = JSON.parse(tpEl.textContent);
  var PLAN = JSON.parse(planEl.textContent);
  var st = { pax: 2, region: 'jp', style: 'value', plan: 0 };
  var state = 'ABC';
  /* v25: 고른 인원·지역·스타일을 이 브라우저에 저장해 새로고침·재방문에도 유지 */
  var SKEY = 'trippick.planner.v1';
  function savePlanner() {
    try { localStorage.setItem(SKEY, JSON.stringify({ pax: st.pax, region: st.region, style: st.style, plan: st.plan })); } catch (e) {}
  }

  function won(n) { return Math.round(n).toLocaleString('ko-KR'); }
  function esc(v) {
    return String(v == null ? '' : v).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }
  function plansOf() { return PLAN.plans[st.region + '|' + st.style] || []; }
  function linesOf(plan, pax) {
    var t = TP.tours[plan.t];
    var short = t.ti.split(' (')[0];
    var out = [{ k: '상품', n: short, u: t.u, unit: t.sa, qty: t.ptm ? 1 : pax,
      sub: t.se + ' · ' + t.ty + (t.ptm ? ' · ' + t.ptl : '') }];
    if (t.ex) out.push({ k: '현장', n: '현장 필수 추가금', u: '', unit: t.ex, qty: pax, sub: t.ba });
    (plan.e || []).forEach(function (id) {
      var e = TP.ess[id];
      if (!e) return;
      out.push({ k: e.c, n: e.n, u: e.u, unit: e.p, qty: e.v ? 1 : pax, sub: e.v ? '1대 기준(차량)' : '' });
    });
    return out;
  }
  function totalOf(plan, pax) {
    return linesOf(plan, pax).reduce(function (s, l) { return s + l.unit * l.qty; }, 0);
  }

  function renderTabs() {
    var tabs = document.getElementById('plTabs');
    if (!tabs) return;
    tabs.innerHTML = plansOf().map(function (plan, i) {
      var t = TP.tours[plan.t];
      return '<button type="button" class="pl-tab" role="tab" data-plan-tab="' + i + '" aria-selected="' + (i === st.plan) + '">' +
        '<span class="pt-b">' + state[i] + '안</span>' +
        '<span class="pt-n">' + esc(t.ci) + ' · ' + esc(t.ty) + '</span>' +
        '<b>' + won(totalOf(plan, st.pax)) + '원</b></button>';
    }).join('');
  }

  function renderNote() {
    var box = document.getElementById('plNoteTop');
    if (!box) return;
    var note = PLAN.notes[st.region + '|' + st.style];
    box.innerHTML = note
      ? '<p class="pl-note-top"><svg class="ic" aria-hidden="true"><use href="#i-info"/></svg><span>' + esc(note) + '</span></p>'
      : '';
  }

  function renderPlan() {
    var list = plansOf();
    var plan = list[st.plan] || list[0];
    if (!plan) return;
    var t = TP.tours[plan.t];
    var ls = linesOf(plan, st.pax);
    var total = totalOf(plan, st.pax);
    var notes = [];
    if (t.ex) notes.push('현장 추가금 근거: ' + t.ba);
    if (t.as) notes.push('별도: ' + t.as);
    if (!(plan.e || []).length) {
      notes.push(t.co === 'kr'
        ? '국내 상품은 eSIM·교통패스가 필요 없어 상품가만 계산했습니다'
        : '이 지역은 eSIM·패스 링크가 없어 상품가만 계산했습니다');
    }
    var course = TP.course && TP.course[t.cid];
    var rows = ls.map(function (l) {
      var name = l.u
        ? '<a href="' + esc(l.u) + '" target="_blank" rel="noopener sponsored">' + esc(l.n) + '</a>'
        : esc(l.n);
      return '<li><span class="pl-k">' + esc(l.k) + '</span>' +
        '<span class="pl-n"><span class="pl-t">' + name + '</span><em>' + esc(l.sub) + '</em></span>' +
        '<span class="pl-q">' + won(l.unit) + (l.qty > 1 ? ' × ' + l.qty : '') + '</span>' +
        '<b>' + won(l.unit * l.qty) + '원</b></li>';
    }).join('');

    body.innerHTML = '<div class="plan on" data-plan="' + st.plan + '">' +
      '<div class="plan-head">' +
        '<span class="plan-badge">' + state[st.plan] + '안</span>' +
        '<h4><a href="' + esc(t.u) + '" target="_blank" rel="noopener sponsored">' + esc(t.ti) + '</a></h4>' +
        '<p class="plan-meta"><span class="flag-chip ' + (t.fl ? 'on' : 'off') + '">' +
          (t.fl ? '항공·숙소 포함' : '항공·숙소 별도') + '</span>' +
          esc(t.se) + ' · ' + esc(t.ty) + ' · ' + esc(t.du) + '</p>' +
        (course ? '<a class="plan-course" href="#course-' + esc(course.id) + '">' + esc(course.title) + ' 코스 일정 보기 →</a>' : '') +
      '</div>' +
      '<ul class="plan-lines">' + rows + '</ul>' +
      '<div class="plan-total">' +
        '<div><span>' + st.pax + '인 총액</span><b>' + won(total) + '원</b></div>' +
        '<div><span>1인 환산</span><b>' + won(total / st.pax) + '원</b></div>' +
      '</div>' +
      '<p class="plan-note">' + esc(notes.join(' · ')) + '</p>' +
    '</div>';
    /* v34: 이 조합의 도시를 표시하고 「한 번에 예약·준비 묶음」을 다시 그린다 */
    body.setAttribute('data-tp-city', t.cid);
    if (window.tpBundle) window.tpBundle.setCity(t.cid, t.ci);
  }

  function renderAll() {
    var paxEl = document.getElementById('paxVal');
    if (paxEl) paxEl.textContent = st.pax + '명';
    var minus = document.querySelector('[data-pax-step="-1"]');
    var plus = document.querySelector('[data-pax-step="1"]');
    if (minus) minus.disabled = st.pax <= 1;
    if (plus) plus.disabled = st.pax >= 6;
    renderNote();
    renderTabs();
    renderPlan();
  }

  document.addEventListener('click', function (e) {
    var step = e.target.closest('[data-pax-step]');
    if (step) {
      var next = st.pax + Number(step.dataset.paxStep);
      if (next < 1 || next > 6) return;
      st.pax = next;
      savePlanner();
      renderAll();
      return;
    }
    var chip = e.target.closest('.pc-chip');
    if (chip) {
      if (chip.dataset.region) {
        st.region = chip.dataset.region;
        document.querySelectorAll('.pc-chip[data-region]').forEach(function (b) {
          b.setAttribute('aria-pressed', String(b === chip));
        });
      } else if (chip.dataset.style) {
        st.style = chip.dataset.style;
        document.querySelectorAll('.pc-chip[data-style]').forEach(function (b) {
          b.setAttribute('aria-pressed', String(b === chip));
        });
      }
      st.plan = 0;
      savePlanner();
      renderAll();
      return;
    }
    var tab = e.target.closest('[data-plan-tab]');
    if (tab) {
      st.plan = Number(tab.dataset.planTab);
      savePlanner();
      renderTabs();
      renderPlan();
    }
  });

  /* v16: 견적 요약 복사 · 링크 공유 · URL 파라미터 복원 */
  function setChips() {
    document.querySelectorAll('.pc-chip[data-region]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.dataset.region === st.region));
    });
    document.querySelectorAll('.pc-chip[data-style]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.dataset.style === st.style));
    });
  }
  function shareUrl() {
    var u = new URL(window.location.href);
    u.hash = 'planner';
    u.searchParams.set('pax', st.pax);
    u.searchParams.set('region', st.region);
    u.searchParams.set('style', st.style);
    u.searchParams.set('plan', st.plan);
    return u.toString();
  }
  function summaryText() {
    var list = plansOf();
    var plan = list[st.plan] || list[0];
    if (!plan) return '';
    var t = TP.tours[plan.t];
    var out = ['[트립픽 예산 견적]', t.ci + ' · ' + t.ty + ' · ' + t.du,
      state[st.plan] + '안 · ' + st.pax + '인 총 ' + won(totalOf(plan, st.pax)) + '원 (1인 ' + won(totalOf(plan, st.pax) / st.pax) + '원)', ''];
    linesOf(plan, st.pax).forEach(function (l) {
      out.push('· ' + l.k + ' ' + l.n + ' ' + won(l.unit) + '원' + (l.qty > 1 ? ' ×' + l.qty : '') + ' = ' + won(l.unit * l.qty) + '원');
    });
    out.push('');
    out.push('※ ' + (t.fl ? '항공·숙소 포함 상품' : '항공·숙소 별도') + ' · 불포함 식사·선택관광 제외');
    out.push('※ 2026.11.20 확인 최저가 · 실제 결제액은 다를 수 있습니다');
    out.push(shareUrl());
    return out.join('\n');
  }
  function copyText(text, msg) {
    function fallback() {
      var ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', '');
      ta.style.position = 'fixed'; ta.style.top = '-1000px';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); } catch (err) {}
      document.body.removeChild(ta);
    }
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(function () { toast(msg); }, function () { fallback(); toast(msg); });
    } else { fallback(); toast(msg); }
  }
  var copyBtn = document.getElementById('plCopySummary');
  var linkBtn = document.getElementById('plCopyLink');
  if (copyBtn) copyBtn.addEventListener('click', function () { copyText(summaryText(), '견적 요약을 복사했어요'); });
  if (linkBtn) linkBtn.addEventListener('click', function () { copyText(shareUrl(), '견적 링크를 복사했어요'); });

  (function restore() {
    try {
      var q = new URLSearchParams(window.location.search);
      /* v25: 공유 링크(?pax=…·region=…)가 없으면 마지막으로 쓰던 설정을 되살린다 */
      if (!q.has('pax') && !q.has('region') && !q.has('style')) {
        var saved = null;
        try { saved = JSON.parse(localStorage.getItem(SKEY) || 'null'); } catch (e0) { saved = null; }
        if (saved) {
          if (saved.pax >= 1 && saved.pax <= 6) st.pax = saved.pax;
          if (saved.region && saved.style && PLAN.plans[saved.region + '|' + saved.style] &&
              document.querySelector('.pc-chip[data-region="' + saved.region + '"]')) {
            st.region = saved.region;
            st.style = saved.style;
          }
        }
      }
      var pax = Number(q.get('pax'));
      if (pax >= 1 && pax <= 6) st.pax = pax;
      var rg = q.get('region'), sty = q.get('style');
      if (rg && sty && PLAN.plans[rg + '|' + sty] &&
          document.querySelector('.pc-chip[data-region="' + rg + '"]') &&
          document.querySelector('.pc-chip[data-style="' + sty + '"]')) { st.region = rg; st.style = sty; }
      var pi = Number(q.get('plan') || 0);
      if (pi >= 0 && pi < plansOf().length) st.plan = pi;
      setChips();
    } catch (err) {}
  })();

  renderAll();
  plReady = true;
  /* 데이터가 늦게 도착했을 때: 그 전에 누른 계산기 버튼을 그대로 다시 눌러 준다 */
  pendingPl.splice(0).forEach(function (sel) { var t = document.querySelector(sel); if (t) { try { t.click(); } catch (e) {} } });
  }
  /* v50: 계산기 데이터는 이 섹션에 가까워졌을 때 받는다. 로드 전에 버튼을 누르면
     그 클릭을 기억해 두었다가 데이터가 오면 재생한다(첫 탭이 먹통이 되지 않게). */
  var plReady = false;
  var pendingPl = [];
  /* 공유 링크(?pax=·region=·style=·plan=)나 #planner 로 바로 들어오면 그 설정이 첫 화면에 맞아야 하므로 즉시 받는다 */
  var plQs = new URLSearchParams(location.search);
  var plDirect = plQs.has('pax') || plQs.has('region') || plQs.has('style') || plQs.has('plan') || location.hash === '#planner';
  if (window.tpLazy) {
    var goPl = window.tpLazy(['tpData', 'plansData'], boot,
      plDirect ? null : { target: '#planner', rootMargin: '900px 0px' });
    document.addEventListener('click', function (e) {
      if (plReady || !e.target.closest) return;
      var el = e.target.closest('#planner .pc-chip, #planner .pl-tab, #planner button, #planner a');
      if (!el) return;
      var sel = '';
      if (el.hasAttribute('data-region')) sel = '.pc-chip[data-region="' + el.getAttribute('data-region') + '"]';
      else if (el.hasAttribute('data-style')) sel = '.pc-chip[data-style="' + el.getAttribute('data-style') + '"]';
      else if (el.hasAttribute('data-plan-tab')) sel = '.pl-tab[data-plan-tab="' + el.getAttribute('data-plan-tab') + '"]';
      else if (el.hasAttribute('data-pax-step')) sel = '[data-pax-step="' + el.getAttribute('data-pax-step') + '"]';
      if (sel && pendingPl.indexOf(sel) < 0) pendingPl.push(sel);
      goPl();
    }, true);
    if (plDirect) goPl();
  } else boot();
})();

/* ============================== 나라별 선물·기념품 ============================== */
(function () {
  var tabs = Array.prototype.slice.call(document.querySelectorAll('[data-gift-tab]'));
  var panels = Array.prototype.slice.call(document.querySelectorAll('.gift-panel'));
  if (!tabs.length || !panels.length) return;

  var KEY = 'trippick.gift.country';

  function setCountry(cid) {
    tabs.forEach(function (t) {
      var on = t.dataset.giftTab === cid;
      t.classList.toggle('on', on);
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
    });
    panels.forEach(function (p) { p.hidden = p.id !== 'gpanel-' + cid; });
    try { localStorage.setItem(KEY, cid); } catch (e) {}
  }

  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { setCountry(t.dataset.giftTab); });
    t.addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      e.preventDefault();
      var n = (i + (e.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length;
      setCountry(tabs[n].dataset.giftTab);
      tabs[n].focus();
    });
  });

  var last = 'jp';
  try { last = localStorage.getItem(KEY) || 'jp'; } catch (e) {}
  if (!document.getElementById('gpanel-' + last)) last = tabs[0].dataset.giftTab;
  setCountry(last);
})();

/* ============================== 도시별 현지 맛집 ============================== */
(function () {
  var tabs = Array.prototype.slice.call(document.querySelectorAll('[data-food-tab]'));
  var panels = Array.prototype.slice.call(document.querySelectorAll('.food-panel'));
  if (!tabs.length || !panels.length) return;

  var KEY = 'trippick.food.city';

  function setCity(cid) {
    tabs.forEach(function (t) {
      var on = t.dataset.foodTab === cid;
      t.classList.toggle('on', on);
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
    });
    panels.forEach(function (p) { p.hidden = p.id !== 'fpanel-' + cid; });
    try { localStorage.setItem(KEY, cid); } catch (e) {}
  }

  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { setCity(t.dataset.foodTab); });
    t.addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      e.preventDefault();
      var n = (i + (e.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length;
      setCity(tabs[n].dataset.foodTab);
      tabs[n].focus();
    });
  });

  /* 카드 id 로 들어오면 그 카드가 있는 도시 탭을 먼저 연다 */
  function cityOf(el) {
    var panel = el && el.closest ? el.closest('.food-panel') : null;
    return panel ? panel.id.replace('fpanel-', '') : '';
  }

  var last = 'osaka';
  try { last = localStorage.getItem(KEY) || 'osaka'; } catch (e) {}
  if (!document.getElementById('fpanel-' + last)) last = tabs[0].dataset.foodTab;

  var hash = (location.hash || '').replace('#', '');
  var target = hash ? document.getElementById(hash) : null;
  if (target && cityOf(target)) last = cityOf(target);
  setCity(last);

  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('.js-food-jump') : null;
    if (!a) return;
    var id = (a.getAttribute('href') || '').replace('#', '');
    var el = id ? document.getElementById(id) : null;
    if (el && cityOf(el)) setCity(cityOf(el));
  });

  /* v75: 검색 색인의 /#tk-… 같은 카드 링크는 지연 조각이 도착한 뒤에 열 수 있다 */
  document.addEventListener('trippick:frag', function () {
    var h = (location.hash || '').replace('#', '');
    if (!h) return;
    var el = document.getElementById(h);
    if (el && cityOf(el)) {
      setCity(cityOf(el));
      if (el.scrollIntoView) el.scrollIntoView({ block: 'center' });
    }
  });
})();

/* ============================== 출국 준비 체크리스트 ============================== */
(function () {
  var tabs = Array.prototype.slice.call(document.querySelectorAll('[data-cl-tab]'));
  var panels = Array.prototype.slice.call(document.querySelectorAll('[data-cl-panel]'));
  if (!tabs.length || !panels.length) return;

  var KEY = 'trippick.checklist.v1';
  var CKEY = 'trippick.checklist.country';
  var store = {};
  try { store = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { store = {}; }

  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) {}
  }

  function refresh(cid) {
    var panel = document.querySelector('[data-cl-panel="' + cid + '"]');
    if (!panel) return;
    var boxes = panel.querySelectorAll('input[data-cl-id]');
    var done = 0;
    boxes.forEach(function (b) {
      if (store[b.dataset.clId]) { b.checked = true; done++; } else { b.checked = false; }
    });
    var count = panel.querySelector('[data-cl-count]');
    var bar = panel.querySelector('[data-cl-bar]');
    if (count) count.textContent = done;
    if (bar) bar.style.width = (boxes.length ? Math.round((done / boxes.length) * 100) : 0) + '%';
    return { done: done, total: boxes.length };
  }

  function setCountry(cid) {
    tabs.forEach(function (t) {
      var on = t.dataset.clTab === cid;
      t.classList.toggle('on', on);
      t.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    panels.forEach(function (p) { p.hidden = p.dataset.clPanel !== cid; });
    refresh(cid);
    try { localStorage.setItem(CKEY, cid); } catch (e) {}
  }

  tabs.forEach(function (t) {
    t.addEventListener('click', function () { setCountry(t.dataset.clTab); });
  });

  /* v75: 탭패널 본문은 지연 조각(tp-frag.js)이 나중에 채우므로 입력·버튼은 위임으로 받는다 */
  document.addEventListener('change', function (e) {
    var b = e.target;
    if (!b || !b.matches || !b.matches('input[data-cl-id]')) return;
    if (b.checked) store[b.dataset.clId] = 1;
    else delete store[b.dataset.clId];
    save();
    refresh(String(b.dataset.clId).split(':')[0]);
  });

  document.addEventListener('click', function (e) {
    var btn = e.target && e.target.closest ? e.target.closest('[data-cl-reset]') : null;
    if (!btn) return;
    var cid = btn.dataset.clReset;
    Object.keys(store).forEach(function (k) {
      if (k.indexOf(cid + ':') === 0) delete store[k];
    });
    save();
    refresh(cid);
    toast('이 나라 체크를 초기화했어요');
  });

  /* 조각이 도착하면 지금 선택된 나라의 체크 수를 다시 맞춘다 */
  document.addEventListener('trippick:frag', function () {
    var on = document.querySelector('.cl-tab.on');
    if (on) refresh(on.dataset.clTab);
  });

  var last = 'jp';
  try { last = localStorage.getItem(CKEY) || 'jp'; } catch (e) {}
  if (!document.querySelector('[data-cl-panel="' + last + '"]')) last = tabs[0].dataset.clTab;
  setCountry(last);

  var mah = document.getElementById('clMah');
  var out = document.getElementById('clVerdict');
  function verdict() {
    if (!mah || !out) return;
    var v = Number(String(mah.value).replace(/[^0-9]/g, ''));
    if (!v) {
      out.className = 'cl-verdict';
      out.textContent = '용량을 넣으면 기내 반입 가능 여부가 바로 나옵니다.';
      return;
    }
    var wh = (v * 3.7) / 1000;
    var n = v.toLocaleString('ko-KR');
    if (wh <= 100) {
      out.className = 'cl-verdict ok';
      out.innerHTML = '<b>' + n + 'mAh ≈ ' + wh.toFixed(1) + 'Wh</b> — 100Wh 이하입니다. 1인 2개까지 기내 휴대할 수 있고, 위탁 수하물에는 넣을 수 없습니다.';
    } else if (wh <= 160) {
      out.className = 'cl-verdict warn';
      out.innerHTML = '<b>' + n + 'mAh ≈ ' + wh.toFixed(1) + 'Wh</b> — 100Wh 초과~160Wh입니다. 기내 휴대는 되지만 체크인 카운터에서 항공사 승인을 받아야 하고, 160Wh 이하 보조배터리·예비배터리를 합쳐 2개까지입니다.';
    } else {
      out.className = 'cl-verdict bad';
      out.innerHTML = '<b>' + n + 'mAh ≈ ' + wh.toFixed(1) + 'Wh</b> — 160Wh를 넘어 기내·위탁 모두 반입할 수 없습니다.';
    }
  }
  if (mah) mah.addEventListener('input', verdict);
  verdict();
})();

/* ============================== 트립닷컴 필터·딥링크 ============================== */
(function () {
  var tabs = Array.prototype.slice.call(document.querySelectorAll('[data-tc-filter]'));
  var cards = Array.prototype.slice.call(document.querySelectorAll('.tc-card'));
  var groups = Array.prototype.slice.call(document.querySelectorAll('[data-tc-group]'));
  if (!tabs.length || !cards.length) return;
  var note = document.getElementById('tcFilterNote');
  var empty = document.getElementById('tcEmpty');
  var BASE_NOTE = note ? note.textContent : '';

  function apply(filter, city) {
    tabs.forEach(function (t) {
      var on = t.dataset.tcFilter === filter;
      t.classList.toggle('on', on);
      t.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    var shown = 0;
    cards.forEach(function (c) {
      var tags = (c.dataset.tags || '').split(' ');
      var show = filter === 'all' || tags.indexOf(filter) >= 0;
      c.hidden = !show;
      c.classList.toggle('is-city', !!city && c.dataset.city === city && show);
      if (show) shown++;
    });
    groups.forEach(function (g) {
      var kind = g.dataset.tcGroup;
      if (filter === 'flight') g.hidden = kind !== 'flight';
      else if (filter === 'all') g.hidden = false;
      else g.hidden = kind !== 'hotel';
    });
    if (empty) empty.hidden = !(filter !== 'all' && filter !== 'flight' && shown === 0);
    if (note) {
      if (city) {
        var card = document.querySelector('.tc-card[data-city="' + city + '"]');
        var label = card ? card.querySelector('.tc-city').textContent.trim() : city;
        note.textContent = '‘' + label + '’ 숙소로 이동했습니다. 체크인 날짜를 넣으면 그날 최저가로 열리고, 위 필터로 다른 도시와 비교할 수 있습니다.';
      } else {
        note.textContent = BASE_NOTE;
      }
    }
  }

  tabs.forEach(function (t) {
    t.addEventListener('click', function () { apply(t.dataset.tcFilter, null); });
  });

  document.addEventListener('click', function (e) {
    var a = e.target.closest('[data-tc-city]');
    if (!a) return;
    e.preventDefault();
    apply('all', a.dataset.tcCity);
    scrollToSection('tripcom');
    var card = document.querySelector('.tc-card[data-city="' + a.dataset.tcCity + '"]');
    if (card) {
      card.classList.add('is-city');
      window.setTimeout(function () { card.focus({ preventScroll: true }); }, 320);
    }
  });
})();

applyFilters();
/* v75: 접힌 비교표·탭패널 조각이 도착하면 필터·정렬 상태를 그 위에 다시 적용한다 */
document.addEventListener('trippick:frag', function () {
  try { applyFilters(); } catch (e) {}
});


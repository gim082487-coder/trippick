/* v100 — 가이드 '요약·링크 복사' + 토스트
   ------------------------------------------------------------------
   content/v100.js → 빌드가 assets/tp-v100.js 로 복사합니다(캐시 버전 ?v=1).

   가이드 상단 '★ 참고 글 저장' 옆 버튼이 data-kkc-text(제목 + 3줄 요약 + 링크)를
   클립보드에 넣고, 화면 아래에 "복사됐어요! 카톡·카페에 바로 붙여넣으세요" 토스트를
   띄웁니다. 서버로 아무것도 보내지 않고, 복사 횟수만 이 브라우저에 셉니다.
*/
(function () {
  'use strict';

  function fallbackCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.top = '-1000px';
    ta.style.left = '-1000px';
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }

  function copy(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).then(function () { return true; },
        function () { return fallbackCopy(text); });
    }
    return Promise.resolve(fallbackCopy(text));
  }

  function toast(msg, bad) {
    var el = document.getElementById('tpToast');
    if (!el) {
      el = document.createElement('div');
      el.id = 'tpToast';
      el.className = 'tp-toast';
      el.setAttribute('role', 'status');
      el.setAttribute('aria-live', 'polite');
      document.body.appendChild(el);
    }
    el.textContent = msg;
    el.classList.toggle('tp-toast--bad', !!bad);
    el.classList.add('on');
    clearTimeout(el._t);
    el._t = setTimeout(function () { el.classList.remove('on'); }, 2800);
  }

  function count() {
    try {
      var d = JSON.parse(localStorage.getItem('tp_clicks_v1') || 'null') || null;
      if (!d) d = { v: 1, total: 0, byPartner: {}, byPage: {}, byDay: {}, recent: [] };
      d.shareCopies = (d.shareCopies || 0) + 1;
      d.shareLast = { page: location.pathname, ts: Date.now() };
      localStorage.setItem('tp_clicks_v1', JSON.stringify(d));
    } catch (e) {}
  }

  document.addEventListener('click', function (e) {
    var btn = e.target && e.target.closest ? e.target.closest('[data-kkc-copy]') : null;
    if (!btn) return;
    e.preventDefault();
    var text = btn.getAttribute('data-kkc-text') || '';
    if (!text) return;
    copy(text).then(function (ok) {
      if (ok) {
        toast('복사됐어요! 카톡·카페에 바로 붙여넣으세요');
        count();
        btn.classList.add('done');
        var label = btn.querySelector('.bm-t');
        if (label) {
          var old = label.textContent;
          label.textContent = '복사됨 ✓';
          setTimeout(function () { label.textContent = old; btn.classList.remove('done'); }, 2400);
        }
      } else {
        toast('복사가 안 됐어요. 주소창의 링크를 길게 눌러 복사해 주세요', true);
      }
    });
  });
})();

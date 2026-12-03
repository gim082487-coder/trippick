/* v88 — 스레드 퍼가기 문구 복사
   ------------------------------------------------------------------
   content/v88.js → 빌드가 assets/tp-v88.js 로 복사합니다(캐시 버전 ?v=1).

   가이드 상단·하단 공유 줄의 [문구만 복사] 버튼이 data-tkit-text 속성(3~4줄 초안 +
   threads UTM 링크)을 클립보드에 넣습니다. [스레드에 올리기]는 빌드 시점에 만든
   threads.com/intent/post 링크라 스크립트가 없어도 동작합니다(모바일은 앱이 열림).

   · 클립보드 권한이 없으면 textarea + execCommand 로 떨어집니다(데스크톱 브라우저 공통).
   · 성공하면 버튼 라벨이 '복사됨 ✓' 로 바뀌고 2.4초 뒤 돌아옵니다.
   · 어디에도 전송하지 않습니다(서버 요청 없음).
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

  function flash(btn, ok) {
    var old = btn.getAttribute('data-label') || btn.textContent;
    btn.setAttribute('data-label', old);
    btn.textContent = ok ? '복사됨 ✓' : '복사 안 됨';
    btn.classList.toggle('done', ok);
    setTimeout(function () {
      btn.textContent = old;
      btn.classList.remove('done');
    }, 2400);
  }

  document.addEventListener('click', function (e) {
    var btn = e.target && e.target.closest ? e.target.closest('[data-tkit-copy]') : null;
    if (!btn) return;
    e.preventDefault();
    var text = btn.getAttribute('data-tkit-text') || '';
    if (!text) return;
    copy(text).then(function (ok) { flash(btn, ok); });
  });

  /* 스레드에 올리기 클릭은 유입 경로를 남기기만 한다(외부 전송 없음). */
  document.addEventListener('click', function (e) {
    var go = e.target && e.target.closest ? e.target.closest('[data-tkit-go]') : null;
    if (!go) return;
    var d = null;
    try {
      d = JSON.parse(localStorage.getItem('tp_clicks_v1') || 'null') || null;
    } catch (err) { d = null; }
    if (!d) d = { v: 1, total: 0, byPartner: {}, byPage: {}, byDay: {}, recent: [] };
    d.threadOpens = (d.threadOpens || 0) + 1;
    d.threadLast = { page: location.pathname, ts: Date.now() };
    try { localStorage.setItem('tp_clicks_v1', JSON.stringify(d)); } catch (err) {}
  });
})();

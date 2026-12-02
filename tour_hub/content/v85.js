/* v85 — 가이드 모바일 하단 퀵 CTA 바
   본문을 지나 스크롤한 뒤(가이드 상단 퀵딜을 이미 지난 시점) 한 줄 바를 띄운다.
   닫으면 이번 방문(세션) 동안 다시 뜨지 않는다. 고정 요소라 레이아웃 시프트 없음. */
(function () {
  var bar = document.getElementById('gqbar');
  if (!bar) return;

  var KEY = 'tp_gqbar_hide';
  var dismissed = false;
  try { dismissed = window.sessionStorage.getItem(KEY) === '1'; } catch (e) { dismissed = false; }
  if (dismissed) return;

  document.body.classList.add('has-gqbar');

  function sync() {
    if (dismissed) return;
    var y = window.pageYOffset || document.documentElement.scrollTop || 0;
    if (y > 640) {
      bar.hidden = false;
    } else {
      bar.hidden = true;
    }
  }

  function close() {
    dismissed = true;
    bar.hidden = true;
    document.body.classList.remove('has-gqbar');
    window.removeEventListener('scroll', sync);
    try { window.sessionStorage.setItem(KEY, '1'); } catch (e) {}
  }

  var x = bar.querySelector('.gqbar-x');
  if (x) x.addEventListener('click', close);
  window.addEventListener('scroll', sync, { passive: true });
  window.addEventListener('resize', sync, { passive: true });
  sync();
})();

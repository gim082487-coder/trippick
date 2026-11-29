/* ============================================================================
   v75: 홈 지연 조각 로더
   ----------------------------------------------------------------------------
   홈 index.html 에서 처음에는 보이지 않는 영역(코스 탭패널 20개 · 도시 맛집 탭패널 ·
   나라별 선물 탭패널 · 출국 체크리스트 탭패널 · 도시별 접힌 비교표)의 본문은
   정적 JSON(data/frags/*.json)으로 빠져 있고, HTML 에는 <div class="lz" data-frag=...>
   자리만 남아 있습니다. 이 스크립트가 그 파일을 받아 자리를 본문으로 갈아 끼웁니다.

   · data-frag-when="idle"  — 화면이 다 그려진 뒤 유휴 시간에 미리 받아 둡니다(탭 클릭 즉시 열림)
   · data-frag-when="near"  — 접힌 비교표: 사용자가 표를 펼치거나, 그 표가 화면 1,200px
                              앞까지 오면 받습니다. (처음 화면·크롤러에게는 전송하지 않음)

   갈아 끼우는 요소는 빌드 때와 같은 클래스·id·hidden 속성을 그대로 가지므로,
   template.html 의 탭 스크립트가 들고 있는 패널 목록도 그대로 맞습니다.
   ============================================================================ */
(function () {
  var cache = {};

  function fetchFile(file) {
    if (!cache[file]) {
      cache[file] = fetch('data/frags/' + file, { credentials: 'same-origin' })
        .then(function (r) { return r.ok ? r.json() : {}; })
        .catch(function () { return {}; });
    }
    return cache[file];
  }

  function apply(file) {
    return fetchFile(file).then(function (map) {
      if (!map) return;
      var els = document.querySelectorAll('[data-frag][data-frag-file="' + file + '"]');
      var filled = 0;
      for (var i = 0; i < els.length; i++) {
        var el = els[i];
        var html = map[el.getAttribute('data-frag')];
        if (typeof html !== 'string' || !html) continue;
        el.outerHTML = html;
        filled++;
      }
      if (!filled) return;
      /* 폰 접기(더 보기)와 찜·비교 버튼 상태는 새로 들어온 카드에 다시 적용한다 */
      if (typeof window.mfApplyAll === 'function') window.mfApplyAll();
      document.dispatchEvent(new CustomEvent('trippick:frag', { detail: { file: file } }));
    });
  }

  function boot() {
    var idleFiles = {}, nearEls = [];
    var all = document.querySelectorAll('[data-frag]');
    for (var i = 0; i < all.length; i++) {
      var el = all[i];
      var when = el.getAttribute('data-frag-when') || 'idle';
      var file = el.getAttribute('data-frag-file');
      if (!file) continue;
      if (when === 'idle') idleFiles[file] = 1;
      else nearEls.push(el);
    }

    /* 1) 탭패널 — 유휴 시간에 미리 */
    var files = Object.keys(idleFiles);
    if (files.length) {
      var goIdle = function () { files.forEach(apply); };
      if ('requestIdleCallback' in window) {
        window.requestIdleCallback(goIdle, { timeout: 2000 });
      } else {
        window.setTimeout(goIdle, 600);
      }
    }

    /* 2) 접힌 비교표 — 펼치거나 가까워질 때 */    nearEls.forEach(function (el) {
      var file = el.getAttribute('data-frag-file');
      var det = el.closest ? el.closest('details') : null;
      if (det) det.addEventListener('toggle', function () { if (det.open) apply(file); });
      var box = el.closest ? (el.closest('section') || el) : el;
      if ('IntersectionObserver' in window) {
        var io = new IntersectionObserver(function (es) {
          for (var k = 0; k < es.length; k++) {
            if (es[k].isIntersecting) { io.disconnect(); apply(file); return; }
          }
        }, { rootMargin: '1200px 0px' });
        io.observe(box);
      } else {
        apply(file);
      }
    });
  }

  /* 탭을 누른 즉시 채우기 — 클릭 지점의 섹션 조각 파일을 바로 받는다(이미 받았으면 캐시) */
  var TAB_FILE = [
    ['[data-course]', 'courses.json'],
    ['[data-food-tab]', 'foods.json'],
    ['[data-gift-tab]', 'gifts.json'],
    ['[data-cl-tab]', 'checklist.json'],
    ['[data-open-cmp]', 'tables.json']
  ];
  document.addEventListener('pointerdown', function (e) {
    if (!e.target || !e.target.closest) return;
    for (var i = 0; i < TAB_FILE.length; i++) {
      if (e.target.closest(TAB_FILE[i][0])) { apply(TAB_FILE[i][1]); return; }
    }
  }, true);

  if (document.readyState === 'complete') boot();
  else window.addEventListener('load', boot);
})();

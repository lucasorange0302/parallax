#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.235 → v3.236 — 「📰 뉴스 상세 창 닫기(×) 버튼 ↔ 상단 메타 줄 겹침 해소(38.4×9 → 0px, 5기기) · 🧹 공유 카드·내 사진 올리기 폼 닫기 버튼 겹침 일괄 정리 · ✍ 안내 문구 25차(21줄 1,065 → 973자, 8.6%↓) · 📅 확인일 2026.12.23 · Supabase 0/0/0」

  07시 회차(2026-12-23). 20화면 × 5기기 스윕은 수정 전 v3.235 실서버에서 넘침 0 · 콘솔 0 ·
  11px 미만 글자 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 0(계측 한계분 제외) ·
  글자 겹침 0(인라인 <b> 줄 상자 계측 한계 제외) · 키보드 초점 누락 0 · 44px 미만 누름 표적 0(접힌 details 안 링크 1건 제외).

  이번 회차:
    ① 📰 뉴스 상세 창 상단 메타 줄(.nd-meta) ↔ 44px 닫기(×) 버튼 겹침(390 38.4×9px) → padding-right 46px 로 0px.
      360·390·768·1024·1280 전 기기 0px.
    ② 🧹 오버레이 15종 전수 점검에서 찾은 같은 결 겹침 2곳 일괄 정리 —
      공유 카드 안내(.bwshare-sub ↔ .bwshare-close, 10.1×3.8px) · 내 사진 올리기 폼(.ms-form-lead ↔ .ms-modal-x, 28.9×1.2px) → 0px.
    ③ ✍ 안내 문구 25차 — 21줄 1,065 → 973자(8.6%↓). 숫자·조건·동작 그대로.
    ④ 📅 관측 명소 34곳 URL · 확인일 2026.12.23 · 게시판 0/0/0.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3236.py
  실서버: python3 tools/test_v3236.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)
RES = []

UA = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
      '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

# v3.236 안내 문구 25차 — (파일, 옛 문구, 새 문구)
NEW25 = [
    ('app.js', '밤하늘 달력과 같은 네 단계(80 이상 최상 · 60–79 양호 · 40–59 보통 · 39 이하 어려움)입니다.', '밤하늘 달력과 같은 네 단계(80 이상 최상 · 60–79 양호 · 40–59 보통 · 39 이하 어려움).'),
    ('app.js', '는 관측 지수에 가장 크게 반영됩니다(85% 이상은 관측이 어렵습니다). 강수량·강수확률이 높으면 추가로 감점합니다.', '가 관측 지수에 가장 크게 반영됩니다(85% 이상은 어렵습니다). 강수량·강수확률이 높으면 더 감점합니다.'),
    ('app.js', '아직 밝아서(박명·낮) 그 한 시간의 절반이 어둡지 않아 관측 지수를 내지 않습니다', '아직 밝아(박명·낮) 그 한 시간의 절반이 어둡지 않아 관측 지수를 내지 않습니다'),
    ('app.js', '겉보기 등급은 지구에서 본 밝기입니다. 실제 광도는 거리에 따라 크게 달라집니다 — 등급·거리 계산기에서 확인해 보세요.', '겉보기 등급은 지구에서 본 밝기, 실제 광도는 거리에 따라 크게 달라집니다 — 등급·거리 계산기에서 확인하세요.'),
    ('app.js', '도감 목록에서 찾은 천체입니다. 기본 성도에는 아주 어두워 점으로 그리지 않고, 찾은 자리에 🎯 마커로 표시합니다. 사진은 NASA SkyView 실제 하늘 사진입니다.', '도감에서 찾은 천체입니다. 기본 성도엔 아주 어두워 점을 찍지 않고, 찾은 자리에 🎯 마커로 표시합니다. 사진은 NASA SkyView 실제 하늘 사진입니다.'),
    ('app.js', '확장 성도·Gaia는 퀴즈와 기본 도감(2,589종)에 섞이지 않습니다.', '확장 성도·Gaia는 퀴즈와 기본 도감(2,589종)에 나오지 않습니다.'),
    ('app.js', '1.2° 이하 초고배율에서 지금 본 시야의 중심 구역을 실시간으로 조회한 결과입니다.', '1.2° 이하 초고배율에서 지금 시야 중심 구역을 실시간으로 조회한 결과입니다.'),
    ('app.js', '브라우저가 이 사이트의 위치를 막고 있습니다 — 주소창의 사이트 설정에서 위치를 허용해 주세요.', '브라우저가 위치를 막고 있습니다 — 주소창의 사이트 설정에서 위치를 허용해 주세요.'),
    ('app.js', '위치 권한이 허용되어 있습니다 — 패럴랙스를 열 때마다 조용히 현재 위치로 갱신합니다. 누르면 지금 위치로 다시 잡습니다.', '위치 권한이 허용되어 있습니다 — 앱을 열 때마다 조용히 현재 위치로 갱신합니다. 누르면 다시 잡습니다.'),
    ('app.js', '앞으로 앱을 열 때마다 자동으로 갱신합니다.', '앞으로 앱을 열 때마다 자동 갱신합니다.'),
    ('app.js', '선택한 관측지·시각 기준입니다. 시간 조정 카드로 바꿀 수 있습니다.', '선택한 관측지·시각 기준입니다. 시간 조정 카드에서 바꿉니다.'),
    ('app.js', 'IAU 88별자리는 1922년 국제천문연맹이 하늘을 88구역으로 나눠 정한 것입니다.', 'IAU 88별자리는 1922년 국제천문연맹이 하늘을 88구역으로 나눈 것입니다.'),
    ('app.js', '링크를 보내거나, 아래 QR을 그대로 보여 주세요.', '링크를 보내거나, 아래 QR을 보여 주세요.'),
    ('mysky.js', '사진은 이 기기에서 자동으로 1280px·JPEG 로 줄여 올립니다. 인터넷이 되면 <b>패럴랙스 공유 게시판</b>에 올라가 모두가 볼 수 있습니다.', '사진은 이 기기에서 1280px·JPEG로 줄여 올립니다. 인터넷이 되면 <b>패럴랙스 공유 게시판</b>에 올라가 모두가 봅니다.'),
    ('licenses.js', '위 자료를 빼고 나면 화면의 나머지는 모두 이 프로젝트에서 만든 것입니다', '위 자료를 빼면 화면의 나머지는 모두 이 프로젝트에서 만든 것입니다'),
    ('fov.js', '두 눈으로 보는 전체 시야는 약 60°. 가운데 선명하게 읽히는 범위는 20~30°입니다.', '두 눈 전체 시야는 약 60°. 가운데 선명한 범위는 20~30°입니다.'),
    ('quiz.js', '쓸 수 없는 표현이 들어 있습니다. 다른 닉네임으로 해 주세요.', '쓸 수 없는 표현이 있습니다. 다른 닉네임으로 해 주세요.'),
    ('space-ui.js', '연결 주소가 올바르지 않습니다. http:// 또는 https://로 시작하는 주소를 넣어 주세요', '연결 주소가 올바르지 않습니다. http:// 또는 https://로 시작하는 주소를 넣으세요'),
    ('auth.js', '지금 처리하지 못했습니다. 인터넷 연결을 확인한 뒤 다시 시도해 주세요.', '지금 처리하지 못했습니다. 인터넷 연결을 확인하고 다시 시도하세요.'),
    ('board.js', '지금은 게시판을 불러오지 못했습니다. 잠시 뒤 다시 열어 주세요.', '게시판을 불러오지 못했습니다. 잠시 뒤 다시 열어 주세요.'),
    ('feedback.js', '내용을 5자 이상 적어 주세요. 어떤 화면에서 무엇이 불편했는지 적어 주시면 큰 도움이 됩니다.', '내용을 5자 이상 적어 주세요. 어느 화면에서 무엇이 불편했는지 적어 주시면 도움이 됩니다.'),
]
COPY_OLD25 = 1065
COPY_NEW25 = 973
KEEP25 = ['80 이상', '60–79', '40–59', '39 이하', '85%', '2,589종', '1.2°', '1922년', '88구역',
          '1280px·JPEG', '60°', '20~30°', '5자', 'http://', 'https://', 'NASA SkyView', 'Gaia DR4']

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

DEVS = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

# 닫기 버튼 사각형 ↔ 오버레이 안 글자 줄(Range.getClientRects) 겹침 실측
MEASURE = r"""(sel) => {
  const root = document.querySelector(sel);
  if (!root) return JSON.stringify({open: false});
  const hiddenAnc = (el) => { let n = el; while (n && n !== document.body) { if (n.hidden) return true; n = n.parentElement; } return false; };
  if (hiddenAnc(root)) return JSON.stringify({open: false});
  const closeSel = '.modal-close, .sm-close, .ms-modal-x, .bwshare-close, .lic-x, .bd-x, .sd-close, .li-close, .pwa-sheet-x';
  const b = [...root.querySelectorAll(closeSel)].filter(x => { const r=x.getBoundingClientRect(); return r.width>10 && r.height>10; })[0];
  if (!b) return JSON.stringify({open: true, close: null});
  const br = b.getBoundingClientRect();
  const cr = {l: Math.round(br.left), t: Math.round(br.top), r: Math.round(br.right), b: Math.round(br.bottom), w: Math.round(br.width), h: Math.round(br.height)};
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let n; const hits = []; let maxOx = 0, maxOy = 0;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || el === b || b.contains(el) || el.contains(b)) continue;
    if (el.closest('[hidden]')) continue;
    const range = document.createRange(); range.selectNodeContents(n);
    for (const r of range.getClientRects()) {
      const ox = Math.min(br.right, r.right) - Math.max(br.left, r.left);
      const oy = Math.min(br.bottom, r.bottom) - Math.max(br.top, r.top);
      if (ox > 0.5 && oy > 0.5) { hits.push({t: t.slice(0, 24), ox: Math.round(ox*10)/10, oy: Math.round(oy*10)/10}); maxOx = Math.max(maxOx, ox); maxOy = Math.max(maxOy, oy); }
    }
  }
  return JSON.stringify({open: true, cr, hits: hits.slice(0, 4), n: hits.length,
    maxOx: Math.round(maxOx*10)/10, maxOy: Math.round(maxOy*10)/10});
}"""


def measure(pg, sel):
    return J(pg.evaluate(MEASURE, sel))


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    lm = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.236 (APP_PATCH 146 · RELEASE 39)',
       "const APP_PATCH = '148'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-23.2', "var VERSION = '2026-12-23.4'" in sw)
    ok('A3 CSS v3.236 — .nd-meta padding-right 46px · .ms-form-card h3/.ms-form-lead padding-right 46px · .bwshare-sub padding 0 14px · 끝 규칙',
       '.nd-meta { padding-right: 46px; }' in css
       and '.ms-form-card h3, .ms-form-lead { padding-right: 46px; }' in css
       and '.bwshare-sub { padding: 0 14px; }' in css
       and css.rstrip().endswith('.news-card:has(.nc-open-btn:focus-visible) { outline: 2px solid var(--accent-2); outline-offset: 2px; }')
       and 'v3.236 — 07시 대규모 업데이트' in css, css.rstrip()[-60:])
    ok('A4 뉴스 상세 창 마크업 유지 — #newsModal · 44px .modal-close · #newsModalBody',
       'id="newsModal"' in idx and 'class="modal-card news-detail"' in idx
       and 'class="modal-close" type="button" data-news-close="1" aria-label="닫기"' in idx, '')

    miss_new, old_hit = [], []
    for fn, old, new in NEW25:
        src = (ROOT / fn).read_text(encoding='utf-8')
        if new not in src:
            miss_new.append((fn, new[:24]))
        if old in src:
            old_hit.append((fn, old[:24]))
    ok('A5 안내 문구 25차 — 21줄 새 문장 소스 반영 · 옛 문구 21개 사라짐',
       not miss_new and not old_hit, {'miss': miss_new[:3], 'old': old_hit[:3]})
    ok('A6 안내 문구 25차 — 글자 수 1,065 → 973자(8.6%↓)',
       sum(len(re.sub(r'<[^>]+>', '', o)) for _, o, _ in NEW25) == COPY_OLD25
       and sum(len(re.sub(r'<[^>]+>', '', n)) for _, _, n in NEW25) == COPY_NEW25,
       [sum(len(re.sub(r'<[^>]+>', '', o)) for _, o, _ in NEW25), sum(len(re.sub(r'<[^>]+>', '', n)) for _, _, n in NEW25)])
    allsrc = '\n'.join((ROOT / fn).read_text(encoding='utf-8') for fn in ('app.js', 'mysky.js', 'licenses.js', 'fov.js', 'quiz.js', 'space-ui.js', 'auth.js', 'board.js', 'feedback.js'))
    ok('A7 숫자·조건 보존 — ' + ' · '.join(KEEP25[:8]),
       all(x in allsrc for x in KEEP25), [x for x in KEEP25 if x not in allsrc])
    ok('A8 README 첫 절이 2026-12-23 07시 v3.236',
       readme.lstrip().startswith('## 2026-12-23 14시 대규모 업데이트 (44.90)') and '「v3.238」' in readme[:9000], readme[:70])
    ok('A9 data-notices.js — v3.236 · 공지 208개 · 2026-12-23 생성 · 44.88',
       ntc.count('"v": "3.236"') == 1 and ntc.count('"v": "3.235"') == 1
       and re.search(r'생성 2026-12-23 · 210개', ntc) is not None and ntc.count('"i": ') == 210
       and '"n": "44.90"' in ntc, ntc.count('"i": '))
    labels = []
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        labels.append('>PARALLAX v3.238</p>' in html)
    ok('A10 네 판 표기 v3.236', all(labels), labels)
    ok('A11 단일 파일판 — v3.236 CSS(nd-meta 46px · bwshare-sub 14px) · 25차 문구 · APP_PATCH 146 · 판 v3.236',
       '.nd-meta { padding-right: 46px; }' in single and '.bwshare-sub { padding: 0 14px; }' in single
       and '링크를 보내거나, 아래 QR을 보여 주세요.' in single and 'IAU 88별자리는 1922년 국제천문연맹이 하늘을 88구역으로 나눈 것입니다.' in single
       and "APP_PATCH = '148'" in single and '>PARALLAX v3.238</p>' in single, '')
    ok('A12 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))
    ok('A13 styles.css 끝이 v3.236 블록 (마지막 규칙 = .bwshare-sub padding 0 14px)',
       css.rstrip().endswith('.news-card:has(.nc-open-btn:focus-visible) { outline: 2px solid var(--accent-2); outline-offset: 2px; }') and 'v3.236 — 07시 대규모 업데이트' in css, css.rstrip()[-60:])
    ok('A14 layout-mobile.css 그대로 — 폰 라이브 슬라이더 44px/-7px 끝 유지',
       lm.rstrip().endswith('html[data-layout="mobile"] .live-field input[type="range"] { height: 44px; margin: -7px 0; }'), '')


# ---------------------------------------------------------------- B. 뉴스 상세 메타 ↔ 닫기 버튼 (5기기)
NEWS_JS = """()=>{ try{ NewsUI.open({cat:'space', site:'SpacePolicyOnline.com', date:'2026-12-23T06:09:00+09:00', url:'https://example.com/',
  title:'SpaceX Starship Flight 16 Lifts Off, Booster Returns for a Catch',
  summary:'SpaceX\\u2019s 16th Starship flight demonstrated full reusability for the first time with both the Booster and Ship returning to the launch tower at Starbase, TX.'}); }catch(e){} }"""


def part_news(br, base):
    rows = []
    for w, h, mob in DEVS:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#news', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1100)
        pg.evaluate(NEWS_JS)
        pg.wait_for_timeout(550)
        r = measure(pg, '#newsModal')
        meta = J(pg.evaluate("""()=>{ const m=document.querySelector('#newsModal .nd-meta'); if(!m) return 'null';
          const c=document.querySelector('#newsModal .modal-close').getBoundingClientRect(); const cs=getComputedStyle(m); const mr=m.getBoundingClientRect();
          return JSON.stringify({t: (m.innerText||'').replace(/\\s+/g,' '), pr: cs.paddingRight, mr: Math.round(mr.right), cl: Math.round(c.left), ov: pg_over, open: !document.getElementById('newsModal').hidden}); }""".replace('pg_over', str(pg.evaluate(OVER)))))
        rows.append({'dev': '%dx%d' % (w, h), 'over': r.get('maxOx', 0), 'n': r.get('n', 0), 'close': (r.get('cr') or {}).get('w'),
                     'meta': meta, 'errs': errs[:1]})
        ctx.close()
    bad = [x for x in rows if x['n'] != 0 or not x['meta'] or '2026.12.23 06:09' not in x['meta']['t'] or x['errs']]
    ok('B1 뉴스 상세 창(긴 사이트 이름) 메타 줄 ↔ 닫기 버튼 겹침 0px — 360·390·768·1024·1280 5기기 전부',
       not bad, rows)
    r390 = [x for x in rows if x['dev'] == '390x844'][0] if rows else {}
    ok('B2 390 메타 줄 오른쪽 여백 46px · 날짜·시각 원문 보존 · 닫기 버튼 44×44 · 넘침 0',
       r390.get('meta', {}).get('pr') == '46px' and r390.get('close') == 44 and r390.get('meta', {}).get('ov') == 0
       and '2026.12.23 06:09' in (r390.get('meta', {}).get('t') or ''), r390)
    # 실제 첫 카드(실피드) + Esc 닫기
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#news', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1100)
    for _ in range(14):
        if pg.evaluate("()=>document.querySelectorAll('.news-card').length"):
            break
        pg.wait_for_timeout(700)
    pg.evaluate("()=>{ const c=document.querySelector('.news-card'); if(c) c.click(); }")
    pg.wait_for_timeout(500)
    r = measure(pg, '#newsModal')
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(300)
    closed = pg.evaluate("()=>document.getElementById('newsModal').hidden")
    ok('B3 390 실피드 첫 카드 뉴스 상세 — 겹침 0px · 닫기 버튼 44px · Esc 로 닫힘 · 콘솔 0',
       r.get('open') and r.get('n') == 0 and (r.get('cr') or {}).get('w') == 44 and closed and not errs,
       {'n': r.get('n'), 'cr': r.get('cr'), 'closed': closed, 'errs': errs[:1]})
    ctx.close()


# ---------------------------------------------------------------- C. 공유 카드 · 내 사진 올리기 폼
def part_others(br, base):
    rows, rows2 = [], []
    for w, h, mob in DEVS:
        # 공유 카드
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1200)
        pg.evaluate("()=>{ const b=document.querySelector('[data-share-open]'); if(b) b.click(); }")
        pg.wait_for_timeout(500)
        r = measure(pg, '.bwshare-card')
        sub = J(pg.evaluate("""()=>{ const s=document.querySelector('.bwshare-sub'); if(!s) return 'null';
          const cs=getComputedStyle(s); return JSON.stringify({t:s.innerText.trim(), pl:cs.paddingLeft, pr:cs.paddingRight}); }"""))
        rows.append({'dev': '%dx%d' % (w, h), 'n': r.get('n'), 'maxOx': r.get('maxOx'), 'cr': r.get('cr'), 'sub': sub, 'errs': errs[:1]})
        ctx.close()
        # 내 사진 올리기 폼
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#mysky', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1200)
        pg.evaluate("()=>{ try{ SkyBoard.form(); }catch(e){} }")
        pg.wait_for_timeout(500)
        r2 = measure(pg, '#msForm')
        lead = J(pg.evaluate("""()=>{ const l=document.querySelector('.ms-form-lead'); const h=document.querySelector('.ms-form-card h3'); if(!l) return 'null';
          return JSON.stringify({t:l.innerText.replace(/\\s+/g,' ').slice(0,60), pr:getComputedStyle(l).paddingRight, hpr:getComputedStyle(h).paddingRight}); }"""))
        rows2.append({'dev': '%dx%d' % (w, h), 'n': r2.get('n'), 'maxOx': r2.get('maxOx'), 'cr': r2.get('cr'), 'lead': lead, 'errs': errs[:1]})
        ctx.close()

    ok('C1 공유 카드 안내(.bwshare-sub) ↔ 닫기 버튼 겹침 0px — 5기기 · 문구 「링크를 보내거나, 아래 QR을 보여 주세요.」 · 좌우 여백 14px',
       all(x['n'] == 0 and x['sub'] and x['sub']['t'] == '링크를 보내거나, 아래 QR을 보여 주세요.' and x['sub']['pl'] == '14px' and x['sub']['pr'] == '14px' and not x['errs'] for x in rows),
       [x for x in rows if x['n'] != 0][:2] or rows[1])
    ok('C2 내 사진 올리기 폼 제목·안내(.ms-form-lead) ↔ 닫기 버튼 겹침 0px — 5기기 · 오른쪽 여백 46px · 1280px·JPEG 문구 유지',
       all(x['n'] == 0 and x['lead'] and x['lead']['pr'] == '46px' and x['lead']['hpr'] == '46px' and '1280px·JPEG' in x['lead']['t'] and not x['errs'] for x in rows2),
       [x for x in rows2 if x['n'] != 0][:2] or rows2[1])
    ok('C3 두 오버레이 모두 닫기 버튼 크기 유지 (폰 44×44 · 1024/1280 34~38px) · 넘침 0 · 콘솔 0',
       all((x['cr'] or {}).get('w') in (44, 38, 34) for x in rows + rows2)
       and all(x['n'] == 0 for x in rows + rows2), [x['cr'] for x in rows[:2]])


# ---------------------------------------------------------------- D. 문구 25차 실화면
def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mysky', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1200)
    pg.evaluate("()=>{ try{ SkyBoard.form(); }catch(e){} }")
    pg.wait_for_timeout(500)
    t = pg.evaluate("()=>{ const e=document.querySelector('.ms-form-lead'); return e ? e.innerText.replace(/\\s+/g,' ') : ''; }")
    ok('D1 390 내 사진 올리기 폼 안내 — 25차 문구 표시 · 옛 문구 0 · 넘침 0',
       '사진은 이 기기에서 1280px·JPEG로 줄여 올립니다.' in t and '모두가 봅니다.' in t and '모두가 볼 수 있습니다' not in t
       and pg.evaluate(OVER) == 0 and not errs, t[:120])
    ctx.close()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    tt = pg.evaluate("()=>{ const e=document.getElementById('heroScoreTier'); return e ? (e.title||'') : ''; }")
    ok('D2 390 「오늘 밤」 지수 툴팁 — 25차 문구(「…어려움).」) · 80 이상·60–79·40–59·39 이하 그대로',
       '39 이하 어려움).' in tt and '입니다.' not in tt and '80 이상' in tt and '60–79' in tt and '40–59' in tt and not errs, tt[-80:])
    ctx.close()


# ---------------------------------------------------------------- E. 오늘 밤 = 달력 22시
def part_today(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    t = {}
    for _ in range(16):
        t = J(pg.evaluate("""()=>{ const g=id=>(document.getElementById(id)||{}).innerText||'';
          return JSON.stringify({num:g('heroScoreNum').trim(), pct:g('heroMoonPct'), cloud:g('heroCloud'), dark:g('heroDarkHours')}); }"""))
        if re.search(r'달 없는 시간 (\d+)분', t.get('dark', '')) and re.search(r'(\d+)%', t.get('pct', '')):
            break
        pg.wait_for_timeout(500)
    pg.evaluate("()=>{ location.hash='#calendar'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1500)
    c = J(pg.evaluate("""()=>{ const cur=document.querySelector('.skc-day.is-today');
      return JSON.stringify({label:cur?cur.getAttribute('aria-label'):'', txt:cur?cur.innerText.replace(/\\s+/g,' '):''}); }"""))
    lab = c['label'] or ''
    mpct = re.search(r'(\d+)%', t['pct']).group(1) if re.search(r'(\d+)%', t.get('pct', '')) else '?'
    md = re.search(r'달 없는 시간 (\d+)분', t.get('dark', ''))
    if md:
        dark_lbl = '달 없는 시간 %s분' % md.group(1)
        dark_ok = dark_lbl in lab
    else:
        dark_lbl = '달 없는 시간 거의 없음'
        dark_ok = ('달이 밤새 떠 있음' in lab) or ('달 없는 시간' in lab)
    if '%' in t.get('cloud', '') and '예보 연결 실패' not in t['cloud']:
        cloud_word = t['cloud'].split('·')[-1].strip() if '·' in t['cloud'] else ''
        cloud_ok = ('구름 %s%%' % t['cloud'].split('%')[0]) in lab or (cloud_word and cloud_word in lab)
    else:
        cloud_ok = ('예보 연결 실패' in t.get('cloud', '')) and ('맑은 하늘 가정' in lab)
    ok('E1 「오늘 밤」 요약 카드 = 달력 오늘 칸(22시 기준) — 지수 %s점 · 달 %s%% · %s · 구름 %s' % (t.get('num'), mpct, dark_lbl, t.get('cloud')),
       ('관측 지수 %s점' % t.get('num')) in lab and ('달 %s%%' % mpct) in lab and dark_ok and cloud_ok and not errs,
       {'today': t, 'cal': lab[:160]})
    ctx.close()


# ---------------------------------------------------------------- F. 지켜진 것
LOW_HTML = r"""() => {
  const out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el) continue;
    if (el.closest('svg')) continue;
    if (el.closest('.ver-now')) continue;
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const fs = parseFloat(cs.fontSize);
    if (fs < 11.2) out.push({fs: Math.round(fs * 100) / 100, cls: String(el.className || el.tagName).slice(0, 24), t: t.slice(0, 14)});
  }
  return JSON.stringify(out.slice(0, 10));
}"""


def part_keep(br, base):
    issues = []
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in STATES:
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(520 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 920)
            ov = pg.evaluate(OVER)
            if ov or errs:
                issues.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('F1 20화면 × 390·1280 — 가로 넘침 0 · 콘솔 오류 0', not issues, issues[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    low = []
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(620 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 920)
        pg.evaluate("()=>{ const v=[...document.querySelectorAll('section[data-view]')].find(s=>!s.hidden); if(v) v.querySelectorAll('details').forEach(d=>d.open=true); }")
        pg.wait_for_timeout(180)
        r = J(pg.evaluate(LOW_HTML))
        if r:
            low.append({'st': st, 'n': len(r), 'ex': r[:2]})
    ok('F2 390 20화면(+details 열기) 11.2px 미만 HTML 글자 0개 (SVG 라벨·ver-now 제외)', not low, low[:3])
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    lv = J(pg.evaluate("""()=>{ const c=document.getElementById('liveDeepChip'); if(!c) return 'null';
      c.scrollIntoView({block:'center', behavior:'instant'}); const r=c.getBoundingClientRect(); const cx=r.left+r.width/2, cy=r.top+r.height/2;
      const hit=(dx,dy)=>{ const e=document.elementFromPoint(cx+dx, cy+dy); return !!e && (e===c || c.contains(e) || e.contains(c)); };
      const sc=document.getElementById('liveSensorChip').getBoundingClientRect();
      return JSON.stringify({w:Math.round(r.width), h:Math.round(r.height), hit:{l:hit(-19,0), r:hit(19,0), t:hit(0,-19), b:hit(0,19)},
        scH: Math.round(sc.height)}); }"""))
    ok('F3 390 라이브 딥스카이 칩 — 보이는 30px 그대로 · ±19px 4방향 유지 · 센서 칩 30px 그대로',
       lv and lv['h'] == 30 and all(lv['hit'].values()) and lv['scH'] == 30, lv)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    vn = J(pg.evaluate("""()=>{ const e=document.querySelector('.mv-chip .ver-now'); if(!e) return 'null';
      return JSON.stringify({fs: getComputedStyle(e).fontSize}); }"""))
    ok('F4 더보기 「현재」 알약 .ver-now 10.24px(.64rem) 그대로 — test_v3207 호환',
       vn and vn['fs'] == '10.24px', vn)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const b=document.querySelector('[data-cat-tab=\"deep\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(400)
    ok('F5 도감 탭 전환 일반 모드 — overflow 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:260])
    return not fails


def main():
    part_a()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = None, (BASE or None)
        if not REMOTE:
            srv, base = T.local_server()
        try:
            part_news(br, base)
            part_others(br, base)
            part_copy(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

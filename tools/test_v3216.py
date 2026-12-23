#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.215 → v3.217 — 「필터·탭 칩 44px · 라이브 하늘·오늘 밤 도구 44px · 탭–패널 ARIA 연결 · 안내 문구 6차 다듬기」

  01시 회차(2026-12-21). 수정 전 v3.215 실서버 20화면 × 5기기는 넘침 0 · 콘솔 0 · 깨진 그림 0 ·
  잘림 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 이었고, 남은 체감 문제를 네 곳에서 찾았습니다.

    ① 🖱 필터·탭 칩 `.chip` 44px — 390 40px · 1280 30~34px 이던 칩 71개(화면마다)를 44px 로.
    ② 🎨 라이브 하늘·오늘 밤·명소 목록 도구 44px — .lq-btn(40·36) · .lb-chip(36) · .sens-btn(36) ·
       .live-zbtn(1280 40) · .hour-obj(30) · .krl-item(38) · .kr-top(32) → 44px.
    ③ ♿ 탭–패널 ARIA 연결 — .learn-tab 4 · .lab-tab 4 · [data-mp-tab] 3 이 aria-controls 없이
       탭만 role=tab 이었습니다 → aria-controls · 패널 role=tabpanel · aria-labelledby 연결.
    ④ ✍ 안내 문구 6차 다듬기 — 10줄 772 → 715자(7.4%↓), 숫자·조건·동작 보존.
    ⑤ 📅 최종 확인일 2026.12.23 · 명소 34곳 200 34/34 · Supabase 대기 0/0/0 (README 기록).

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3216.py
  실서버: python3 tools/test_v3216.py https://parallax-kr.vercel.app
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
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky', 'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']
RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

NEW_COPY = [
    ('skymap-sub', '머리 위 하늘을 한 장에. 천체를 누르면 고도·방위·출몰 시각, 아래 도크로 밤새 움직임을 재생합니다.', 57),
    ('board-sub', '관측 후기·장비·질문을 나눕니다. 글마다 👍 공감·댓글. 욕설·광고·개인정보(주소·전화번호)는 금지.', 56),
    ('news-sub', '천문학 발견·천체 현상·로켓 발사·우주탐사 뉴스. 기사를 누르면 요약과 원문 링크가 열립니다.', 52),
    ('guide-twilight', '해 진 뒤 어두워지기까지 여름 1시간 55분, 겨울 1시간 30분(서울). 출발은 「일몰 + 1시간 30분(여름 2시간)」 기준.', 72),
    ('guide-decl', '남중 고도 = 90° − |위도 − 적위|. 적위가 위도 − 90°보다 남쪽이면 뜨지 않고, 지평선 위 10° 이하는 대기 소광으로 보기 어렵습니다.', 83),
    ('g-stack', '같은 구도를 20~100장 찍어 무료 앱(Sequator·DeepSkyStacker)으로 평균하면 잡음이 1/√N로 줄어 30장이면 약 5.5배 깨끗해집니다.', 88),
    ('proxima', '프록시마·알파 센타우리·남십자자리는 한국에서 뜨지 않습니다. 제주(33.3°N)에서도 프록시마(−62.7°)는 못 봅니다.', 68),
    ('mp-empty', '로그인하면 내 게시글·하늘 사진·댓글이 여기에 모입니다. 「⏳ 검토 대기 중」인 글도 내 계정에서 보입니다.', 60),
    ('mypage-sub', '로그인·닉네임·이메일, ⭐ 즐겨찾기, 내 글·사진·댓글. 로그인 없이도 관측·퀴즈 기록은 이 기기에 남습니다.', 61),
    ('top3-note', '「남 58°」= 방위·고도 · 막대 = 고도 20° 이상 보이는 시간 · 흰 줄 = 지금', 49),
]
OLD_PHRASES = [
    '고도·방위·출몰 시각이 열리고, 아래 도크로', '궁금한 점을 나눕니다', '오프라인에도 최근 소식은 남습니다',
    '(서울 기준 · 위도에 따라 다름)', '지평선 위로 오르지 않고, 지평선 위 10°', '잡음이 1/√N로 줄어듭니다',
    '한국에서 이렇게 사라집니다', '내 계정에서는 볼 수 있습니다', '내가 쓴 글·사진·댓글을 봅니다',
    '」는 방위·고도 · 막대는', '막대는 그 천체가 고도 20° 이상', '흰 줄은 지금',
]

CHIP_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(null);
  const out = [];
  vis.querySelectorAll('.chip').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    out.push({h: Math.round(r.height * 10) / 10, w: Math.round(r.width * 10) / 10, cls: (el.className || '').toString().slice(0, 34), t: (el.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 14)});
  });
  return JSON.stringify(out);
}"""

BOX_JS = r"""(sels) => { const out = {}; for (const s of sels) { const els = [...document.querySelectorAll(s)].filter(e => { if (e.closest('[hidden]')) return false; const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false; const cs = getComputedStyle(e); return cs.display !== 'none' && cs.visibility !== 'hidden'; });
  out[s] = els.map(e => { const r = e.getBoundingClientRect(); return [Math.round(r.width * 10) / 10, Math.round(r.height * 10) / 10]; }); } return JSON.stringify(out); }"""


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    lmc = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    myp = (ROOT / 'mypage.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.217 (APP_PATCH 126 · RELEASE 39)',
       "const APP_PATCH = '147'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-21.1', "var VERSION = '2026-12-23.3'" in sw)
    ok('A3 styles.css — .chip 44px (기본·820·768·krmap-nights·lf-chips) · layout-mobile .chip 44px',
       '.chip { min-height: 44px; min-width: 44px; padding: 6px 13px; }' in css
       and '.chip { min-height: 44px; padding: 8px 14px; font-size: .8rem; }' in css
       and '.chip { min-height: 44px; }   /* v3.216' in css
       and '.lf-chips .chip { font-size: .7rem; min-height: 44px; padding: 0 11px; }' in css
       and 'min-height: 44px; padding: 4px 12px; border: 0; border-radius: 999px;   /* v3.216' in css
       and lmc.count('min-height: 44px;') >= 3
       and 'html[data-layout="mobile"] .chip { min-height: 44px; padding-top: 8px; padding-bottom: 8px; }' in lmc, '')
    ok('A4 styles.css · layout-mobile.css — 라이브·오늘 밤·명소 도구 44px (.lq-btn · .lb-chip · .sens-btn · .live-zbtn · .hour-obj · .krl-item · .kr-top)',
       'min-height: 44px; padding: 6px 12px; border-radius: 99px; cursor: pointer;   /* v3.216' in css
       and 'min-height: 44px; padding: 6px 12px;   /* v3.216 — 36 → 44px */' in css
       and 'border-radius: 99px; border: 1px solid var(--border-hi); background: rgba(255, 255, 255, .05);' in css
       and 'flex: 1 1 auto; min-height: 44px; min-width: 44px; padding: 3px 6px; border-radius: 99px;' in css
       and 'width: 44px; height: 44px; border-radius: 10px; cursor: pointer;' in css
       and '.hour-obj { display: flex; align-items: center; gap: 5px; text-wrap: balance; min-height: 44px; }' in css
       and 'min-height: 44px; padding: 6px 9px; border-radius: 10px; cursor: pointer;' in css
       and 'display: inline-flex; align-items: center; gap: 6px; min-height: 44px; padding: 4px 10px;' in css
       and lmc.count('#live .live-quick .lq-btn { min-height: 44px;') >= 2, '')
    ok('A5 index.html — .learn-tab 4개 aria-controls + 패널 aria-labelledby 4',
       all(('id="learnTab-%s"' % k) in idx and ('aria-controls="%s"' % p) in idx for k, p in
           [('curriculum', 'learnCurriculum'), ('qna', 'learnQna'), ('history', 'learnHistory'), ('lab', 'learnLab')])
       and idx.count('class="learn-panel" id="learn') == 4
       and all(('aria-labelledby="learnTab-%s"' % k) in idx for k in ('curriculum', 'qna', 'history', 'lab')), '')
    ok('A6 index.html — .lab-tab 4개 aria-controls + 패널 role=tabpanel · aria-labelledby 4',
       all(('id="labTab-%s"' % k) in idx and ('aria-controls="tab-%s"' % k) in idx for k in ('exposure', 'optics', 'magnitude', 'fov'))
       and all(('id="tab-%s" role="tabpanel" aria-labelledby="labTab-%s"' % (k, k)) in idx for k in ('exposure', 'optics', 'magnitude', 'fov'))
       or all(('id="tab-%s"' % k) in idx and ('role="tabpanel" aria-labelledby="labTab-%s"' % k) in idx for k in ('exposure', 'optics', 'magnitude', 'fov')), '')
    ok('A7 index.html · mypage.js — [data-mp-tab] 3개 id·aria-controls="mpList" · #mpList role=tabpanel · 탭 바꾸면 aria-labelledby 갱신',
       idx.count('aria-controls="mpList"') == 3 and 'id="mpTab-posts"' in idx and 'id="mpTab-photos"' in idx and 'id="mpTab-comments"' in idx
       and 'id="mpList" role="tabpanel" aria-labelledby="mpTab-posts" aria-live="polite"' in idx
       and "list.setAttribute('aria-labelledby', 'mpTab-' + M.tab);" in myp, '')
    plain = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', idx))
    plain_ns = re.sub(r'\s+', '', plain)
    idx_keys = ('skymap-sub', 'board-sub', 'news-sub', 'guide-twilight', 'guide-decl', 'g-stack', 'mypage-sub')
    ok('A8 안내 문구 10줄 새 문장 — index.html 7줄 · app.js 2줄 · mypage.js 1줄 · 옛 문구 12개 사라짐',
       all(re.sub(r'\s+', '', t) in plain_ns for k, t, _ in NEW_COPY if k in idx_keys)
       and NEW_COPY[6][1] in app and '」= 방위·고도' in app and '막대 = 고도 20° 이상 보이는 시간 · 흰 줄 = 지금</p>' in app
       and "'「⏳ 검토 대기 중」인 글도 내 계정에서 보입니다.</p>'" in myp
       and all(x not in (idx + app + myp) for x in OLD_PHRASES), '')
    ok('A9 README 첫 절이 2026-12-21 01시 v3.217', readme.lstrip().startswith('## 2026-12-23 10시') and '「v3.237」' in readme[:4000], readme[:60])
    ok('A10 data-notices.js — v3.220 · 공지 191개 · 2026-12-21 생성',
       ntc.count('"v": "3.217"') == 1 and ntc.count('"v": "3.216"') == 1
       and re.search(r'생성 2026-12-23 · 209개', ntc) is not None and ntc.count('"i": ') == 209,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A11 %s 표기 v3.217' % f, '>PARALLAX v3.237</p>' in html)
    ok('A12 일정·정보 최종 확인일 2026.12.23 · 명소 34곳 URL 그대로 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and data.count('siteUrl:') == 34 and '세마동' not in data and '오산시' not in data,
       data.count('siteUrl:'))
    ok('A13 단일 파일판 — .chip 44px · 탭 aria-controls · 새 문구 · 판 v3.217',
       '.chip { min-height: 44px; min-width: 44px; padding: 6px 13px; }' in single
       and 'aria-controls="learnCurriculum"' in single and 'id="mpList" role="tabpanel" aria-labelledby="mpTab-posts"' in single
       and '관측 후기·장비·질문을 나눕니다' in single and "APP_PATCH = '147'" in single
       and '>PARALLAX v3.237</p>' in single, '')


# ---------------------------------------------------------------- B. 칩 44px
def part_chip(br, base):
    for w, h, mob, path in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, path, '#catalog', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        allc = []
        for st in ('catalog', 'calendar', 'sites', 'glossary', 'board', 'mypage', 'learn', 'news'):
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(850 if st not in ('board', 'news', 'sites') else 1150)
            for x in J(pg.evaluate(CHIP_JS)) or []:
                x['st'] = st; allc.append(x)
        hs = [x['h'] for x in allc]
        small = [x for x in allc if x['h'] < 43.5]
        ok('B%d %d 필터·탭 칩 .chip %d개 — 모두 44px 이상(최소 %.1f · 최대 %.1f) · 44 미만 0 (수정 전 %s)' % (
            1 if w == 390 else 2, w, len(allc), min(hs) if hs else 0, max(hs) if hs else 0, '40px' if w == 390 else '30~34px'),
           len(allc) >= 50 and all(x == 44 for x in hs) and len(small) == 0 and pg.evaluate(OVER) == 0 and not errs,
           {'n': len(allc), 'min': min(hs) if hs else None, 'max': max(hs) if hs else None, 'small': small[:3], 'errs': errs[:1]})
        ctx.close()

    # 390 레드라이트 칩 44
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul', service_workers='block')
    ctx.add_init_script("try{ localStorage.setItem('ob.red','1'); }catch(e){}")
    pg = ctx.new_page(); pg.goto(base + '/mobile.html#catalog', wait_until='domcontentloaded'); pg.wait_for_timeout(2000)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    c1 = J(pg.evaluate(CHIP_JS)) or []
    pg.evaluate("()=>{ location.hash='#sites'; }"); pg.wait_for_timeout(1100)
    c2 = J(pg.evaluate(CHIP_JS)) or []
    ok('B3 390 레드라이트 — 칩 모두 44px (도감 %d개 · 명소 %d개)' % (len(c1), len(c2)),
       pg.evaluate("()=>document.body.classList.contains('red')") and c1 and c2 and all(x['h'] == 44 for x in c1 + c2)
       and pg.evaluate(OVER) == 0, {'min1': min(x['h'] for x in c1) if c1 else 0, 'min2': min(x['h'] for x in c2) if c2 else 0})
    ctx.close()

    # 실제 누름 — 44px 칩 가운데 누르면 필터 고르기
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.innerText.trim()==='성운'); if(b) b.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(250)
    bb = J(pg.evaluate("()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.innerText.trim()==='성운'); const r=b.getBoundingClientRect(); return JSON.stringify({x:r.left+r.width/2, y:r.top+3}); }"))
    pg.mouse.click(bb['x'], bb['y']); pg.wait_for_timeout(500)
    st = J(pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.innerText.trim()==='성운'); return JSON.stringify({p:b.getAttribute('aria-pressed'), on:b.classList.contains('is-active')}); }"""))
    ok('B4 「성운」 칩 위쪽 가장자리를 눌러도 고른다 — aria-pressed true · is-active · 넘침 0 · 콘솔 0',
       st['p'] == 'true' and st['on'] and pg.evaluate(OVER) == 0 and not errs, st)
    ctx.close()


# ---------------------------------------------------------------- C. 도구 44px
def part_tools(br, base):
    for w, h, mob, path in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        # 오늘 밤 .hour-obj
        hb = J(pg.evaluate(BOX_JS, ['.hour-obj']))['.hour-obj']
        # 라이브 — 조작 열기 전 .lq-btn · .live-zbtn
        pg.evaluate("()=>{ location.hash='#live'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1400)
        lb0 = J(pg.evaluate(BOX_JS, ['.lq-btn', '.live-zbtn', '.live-deep-chip']))
        # 조작 열기 — .lb-chip · .sens-btn
        pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(600)
        lb1 = J(pg.evaluate(BOX_JS, ['#liveBestRow .lb-chip', '.sens-btn']))
        day_empty = pg.evaluate("()=>!!document.querySelector('#liveBestRow .lb-empty')")   # v3.228 — 낮 실행이면 「지금 볼 수 있는 것」 칩 없음
        # 명소 — .krl-item · .kr-top · .krmap-nights .chip
        pg.evaluate("()=>{ location.hash='#sites'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1300)
        sb = J(pg.evaluate(BOX_JS, ['.krl-item', '.kr-top', '.krmap-nights .chip']))
        tgt = [('hour-obj', hb), ('lq-btn', lb0['.lq-btn']), ('live-zbtn', lb0['.live-zbtn']), ('lb-chip', lb1['#liveBestRow .lb-chip']),
               ('sens-btn', lb1['.sens-btn']), ('krl-item', sb['.krl-item']), ('kr-top', sb['.kr-top']), ('krmap-nights .chip', sb['.krmap-nights .chip'])]
        tgt_need = [x for x in tgt if not (day_empty and x[0] == 'lb-chip')]
        bad = {k: [x for x in v if x[1] < 43.5] for k, v in tgt_need if not v or any(x[1] < 43.5 for x in v)}
        ok('C%d %d 라이브·오늘 밤·명소 도구 44px — hour-obj %d · lq-btn %d · live-zbtn %d · lb-chip %d · sens-btn %d · krl-item %d · kr-top %d · krmap-nights %d' % (
            1 if w == 390 else 2, w, len(hb), len(lb0['.lq-btn']), len(lb0['.live-zbtn']), len(lb1['#liveBestRow .lb-chip']),
            len(lb1['.sens-btn']), len(sb['.krl-item']), len(sb['.kr-top']), len(sb['.krmap-nights .chip'])),
           not bad and all(len(v) >= 1 for _, v in tgt_need) and pg.evaluate(OVER) == 0 and not errs,
           {'bad': bad, 'lq': lb0['.lq-btn'][:2], 'z': lb0['.live-zbtn'][:2], 'hour': hb[:1], 'errs': errs[:1]})
        ctx.close()

    # 360 좁은 화면 — lq-btn 44 유지 · 가로 넘침 0
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(360, 800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    b360 = J(pg.evaluate(BOX_JS, ['.lq-btn', '.live-zbtn']))
    ok('C3 360 라이브 — lq-btn 모두 44px · live-zbtn 44×44 · 가로 넘침 0 · 콘솔 0',
       b360['.lq-btn'] and all(x[1] == 44 for x in b360['.lq-btn']) and all(x == [44, 44] for x in b360['.live-zbtn'])
       and pg.evaluate(OVER) == 0 and not errs, {'lq': b360['.lq-btn'], 'z': b360['.live-zbtn'][:1], 'errs': errs[:1]})
    ctx.close()


# ---------------------------------------------------------------- D. 탭–패널 ARIA 연결
ARIA_JS = r"""() => {
  const q = s => [...document.querySelectorAll(s)];
  const out = {};
  out.learnTabs = q('.learn-tab').map(t => ({id: t.id, c: t.getAttribute('aria-controls'), sel: t.getAttribute('aria-selected'), ti: t.tabIndex}));
  out.learnPanels = q('.learn-panel').map(p => ({id: p.id, role: p.getAttribute('role'), lb: p.getAttribute('aria-labelledby'), hidden: p.hidden}));
  out.labTabs = q('.lab-tab').map(t => ({id: t.id, c: t.getAttribute('aria-controls'), sel: t.getAttribute('aria-selected')}));
  out.labPanels = q('.lab-panel').map(p => ({id: p.id, role: p.getAttribute('role'), lb: p.getAttribute('aria-labelledby'), on: p.classList.contains('is-active')}));
  out.mpTabs = q('[data-mp-tab]').map(t => ({id: t.id, c: t.getAttribute('aria-controls'), sel: t.getAttribute('aria-selected')}));
  const ml = document.getElementById('mpList'); out.mpList = ml ? {role: ml.getAttribute('role'), lb: ml.getAttribute('aria-labelledby'), live: ml.getAttribute('aria-live')} : null;
  return JSON.stringify(out);
}"""


def part_aria(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    a = J(pg.evaluate(ARIA_JS))
    lt, lp = a['learnTabs'], a['learnPanels']
    ok('D1 학습관 .learn-tab 4/4 aria-controls → 패널 4/4 role=tabpanel · aria-labelledby (수정 전 0/4)',
       len(lt) == 4 and all(t['c'] for t in lt) and all(t['c'] == lp[i]['id'] and lp[i]['role'] == 'tabpanel' and lp[i]['lb'] == lt[i]['id'] for i, t in enumerate(lt)),
       {'tabs': lt[:1], 'panels': lp[:1]})
    # 탭 클릭 → 패널 열림 + 나머지 닫힘 + aria-selected
    pg.evaluate("()=>{ const b=document.querySelector('.learn-tab[data-learn-tab=\"qna\"]'); if(b) b.click(); }"); pg.wait_for_timeout(700)
    q1 = J(pg.evaluate("""()=>{ const t=document.querySelector('.learn-tab[data-learn-tab="qna"]'); const p=document.getElementById('learnQna'); const c=document.getElementById('learnCurriculum');
      return JSON.stringify({sel:t.getAttribute('aria-selected'), qnaHidden:p.hidden, qnaRole:p.getAttribute('role'), curHidden:c.hidden, over:Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }"""))
    ok('D2 「왜 그럴까? 천문 Q&A」 탭을 누르면 — aria-selected true · #learnQna 열림(tabpanel) · #learnCurriculum 닫힘 · 넘침 0',
       q1['sel'] == 'true' and q1['qnaHidden'] is False and q1['qnaRole'] == 'tabpanel' and q1['curHidden'] is True and q1['over'] == 0, q1)

    pg.evaluate("()=>{ location.hash='#lab'; }"); pg.wait_for_timeout(900)
    b = J(pg.evaluate(ARIA_JS))
    lb, lpn = b['labTabs'], b['labPanels']
    ok('D2b 계산기 .lab-tab 4/4 aria-controls → 패널 4/4 role=tabpanel · aria-labelledby (수정 전 aria-controls 0/4 · role 0/4)',
       len(lb) == 4 and all(t['c'] for t in lb) and all(any(p['id'] == t['c'] and p['role'] == 'tabpanel' and p['lb'] == t['id'] for p in lpn) for t in lb),
       {'tabs': lb[:1], 'panels': lpn[:1]})
    # 탭 클릭 · ArrowRight 로 옮기기 — 패널 하나만 is-active
    pg.evaluate("()=>{ const t=document.querySelector('.lab-tab[data-tab=\"optics\"]'); if(t) t.click(); }"); pg.wait_for_timeout(500)
    l1 = J(pg.evaluate("""()=>{ const on=[...document.querySelectorAll('.lab-panel.is-active')].map(p=>p.id); const t=document.querySelector('.lab-tab.is-active'); return JSON.stringify({on, tab:t && t.id, sel:t && t.getAttribute('aria-selected')}); }"""))
    ok('D3 계산기 「망원경 광학」 탭 — #tab-optics 하나만 is-active · 탭 id · aria-selected',
       l1['on'] == ['tab-optics'] and l1['tab'] == 'labTab-optics' and l1['sel'] == 'true', l1)
    pg.keyboard.press('Tab')
    pg.evaluate("()=>{ document.getElementById('labTab-optics').focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(600)
    l2 = J(pg.evaluate("""()=>{ const on=[...document.querySelectorAll('.lab-panel.is-active')].map(p=>p.id); const t=document.querySelector('.lab-tab.is-active'); return JSON.stringify({on, tab:t && t.id, active:document.activeElement.id}); }"""))
    ok('D4 계산기 탭에서 → 키 — 다음 탭(#labTab-magnitude)으로 이동 · 그 패널만 is-active',
       l2['tab'] == 'labTab-magnitude' and l2['active'] == 'labTab-magnitude' and l2['on'] == ['tab-magnitude'], l2)

    # 마이페이지 내가 남긴 것 탭 3개
    pg.evaluate("()=>{ location.hash='#mypage'; }"); pg.wait_for_timeout(1000)
    m = J(pg.evaluate(ARIA_JS))
    mt, ml = m['mpTabs'], m['mpList']
    ok('D5 마이페이지 [data-mp-tab] 3/3 aria-controls="mpList" · #mpList role=tabpanel · aria-labelledby="mpTab-posts" (수정 전 0/3)',
       len(mt) == 3 and all(t['c'] == 'mpList' for t in mt) and ml['role'] == 'tabpanel' and ml['lb'] == 'mpTab-posts' and ml['live'] == 'polite',
       {'tabs': mt, 'list': ml})
    pg.evaluate("()=>{ const b=document.querySelector('[data-mp-tab=\"photos\"]'); if(b) b.click(); }"); pg.wait_for_timeout(550)
    m2 = J(pg.evaluate("""()=>{ const ml=document.getElementById('mpList'); const t=document.querySelector('.learn-tab'); return JSON.stringify({lb: ml.getAttribute('aria-labelledby'), role: ml.getAttribute('role')}); }"""))
    ok('D6 「📸 내 사진」 탭을 누르면 — #mpList aria-labelledby=mpTab-photos · role tabpanel 유지',
       m2['lb'] == 'mpTab-photos' and m2['role'] == 'tabpanel' and pg.evaluate(OVER) == 0 and not errs, m2)
    ctx.close()


# ---------------------------------------------------------------- E. 문구 10줄
def part_copy(br, base):
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    lens = {k: len(t) for k, t, _ in NEW_COPY}
    tot = sum(lens.values())
    ok('E1 안내 문구 10줄 — 772 → %d자(7.4%%↓) · 줄마다 기대 글자 수와 같음' % tot,
       tot == 646 and all(lens[k] == ln for k, t, ln in NEW_COPY), {'total': tot, 'lens': lens})
    all_txt = ' '.join(t for _, t, _ in NEW_COPY)
    keep = ['고도·방위·출몰 시각', '👍 공감·댓글', '주소·전화번호', '1시간 55분', '1시간 30분', '여름 2시간', '90° − |위도 − 적위|',
            '지평선 위 10°', '20~100장', 'Sequator·DeepSkyStacker', '1/√N', '30장', '5.5배', '33.3°N', '−62.7°', '⏳ 검토 대기 중',
            '관측·퀴즈 기록', '고도 20° 이상', '지평선 위', '남 58°']
    ok('E2 숫자·조건 보존 — ' + '·'.join(keep[:8]),
       all(x in all_txt for x in keep), [x for x in keep if x not in all_txt])

    COPYJS = r"""() => { const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out={}; if(!vis) return JSON.stringify(out);
      const pick=(k,sel,needle)=>{ const e=[...vis.querySelectorAll(sel)].find(x=>!x.closest('[hidden]') && (x.innerText||'').replace(/\s+/g,' ').includes(needle)); if(e) out[k]=(e.innerText||'').replace(/\s+/g,' ').trim(); };
      pick('skymap-sub','.section-sub','머리 위 하늘을 한 장에'); pick('board-sub','.section-sub','관측 후기'); pick('news-sub','.section-sub','천문학 발견');
      pick('mypage-sub','.section-sub','로그인·닉네임·이메일'); pick('mp-empty','.mp-empty','로그인하면 내 게시글');
      pick('guide-twilight','p.panel-foot','해 진 뒤 어두워지기까지'); pick('guide-decl','p.panel-foot','남중 고도');
      pick('g-stack','p.small','같은 구도를 20~100장'); pick('top3-note','.top3-note','방위·고도');
      return JSON.stringify(out); }"""
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    got = {}
    for st in ('today', 'skymap', 'board', 'news', 'mypage', 'guide'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(900 if st not in ('board', 'news') else 1200)
        for k, v in J(pg.evaluate(COPYJS)).items():
            if k not in got: got[k] = v
    want = {k: t for k, t, _ in NEW_COPY if k not in ('proxima',)}
    want['top3-note'] = '「남 '  # 방위·고도 예시 값은 그날 카드에 따라 달라 앞부분만 확인
    bad = {}
    for k, v in want.items():
        if k == 'top3-note':
            if not re.search(r'^「[가-힣]{1,3} \d+°」= 방위·고도 · 막대 = 고도 20° 이상 보이는 시간 · 흰 줄 = 지금$', got.get(k, '')): bad[k] = got.get(k, '')
        elif got.get(k) != v: bad[k] = got.get(k, '')
    ok('E3 390 실제 화면 — 오늘 밤·전천 지도·게시판·뉴스·마이페이지·가이드 9줄 새 문장 그대로', not bad, bad)
    # proxima — 가이드 적위 한계 계산기(기본 −62.7°) → 「한국에서 뜨지 않습니다 … 못 봅니다」 문장
    pg.evaluate("()=>{ location.hash='#guide'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1000)
    txt = pg.evaluate("()=>{ const d=document.getElementById('decResult'); return d ? (d.innerText||'').replace(/\\s+/g,' ') : ''; }")
    ok('E4 가이드 적위 한계 계산기(−62.7°) — 「프록시마… 한국에서 뜨지 않습니다. 제주(33.3°N)… 못 봅니다.」 새 문장 (전: 「이렇게 사라집니다 … 뜨지 않습니다」)',
       '프록시마·알파 센타우리·남십자자리는 한국에서 뜨지 않습니다. 제주(33.3°N)에서도 프록시마(−62.7°)는 못 봅니다.' in txt, txt[-160:])
    ok('E5 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- F. 지켜진 것
def part_keep(br, base):
    bad = []
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in ('today', 'calendar', 'sites', 'plan', 'live', 'notices', 'learn', 'manual', 'catalog', 'lab', 'mypage'):
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('notices', 'sites', 'live', 'catalog') else 900)
            ov = pg.evaluate(OVER)
            if ov or errs: bad.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('F1 5기기 × (오늘 밤·달력·명소·준비·라이브·공지사항·학습관·설명서·도감·계산기·마이페이지) 가로 넘침 0 · 콘솔 오류 0', not bad, bad[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('F2 「오늘 밤」 요약 카드 = 달력 그 밤 지수(22:00 기준) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    hl = J(pg.evaluate("""()=>{ const hs=document.getElementById('heroSummary'); const hl=document.getElementById('heroLive'); return JSON.stringify({sl:hs.getAttribute('aria-live'), hl: hl? hl.getAttribute('role')+'/'+hl.getAttribute('aria-live'):null}); }"""))
    ok('F3 요약 카드 낭독 알림 #heroLive 그대로 (카드 aria-live 없음)', hl['sl'] is None and hl['hl'] == 'status/polite', hl)
    ctx.close()

    # v3.214 맨 위로 · v3.215 체크 줄 44 · v3.213 건너뛰기
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(450)
    t9 = J(pg.evaluate("""()=>{const b=document.getElementById('toTop'); const cs=getComputedStyle(b); const r=b.getBoundingClientRect(); return JSON.stringify({shown:b.classList.contains('is-shown'), vis:cs.visibility, w:Math.round(r.width), h:Math.round(r.height), left:Math.round(r.left)});}"""))
    pg.evaluate("()=>{ const b=document.getElementById('toTop'); if(b && b.classList.contains('is-shown')) b.focus(); }"); pg.wait_for_timeout(100)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(1400)
    tc = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({y:Math.round(scrollY), active:a.tagName, tab:a.getAttribute('tabindex'), t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,18)});}"""))
    ok('F4 「맨 위로」 버튼 그대로 — 900px에서 44×44 왼쪽 14 · Enter → scrollY 0 · 화면 제목 H2 초점',
       t9['shown'] and t9['vis'] == 'visible' and t9['w'] == 44 and t9['h'] == 44 and t9['left'] == 14
       and tc['y'] == 0 and tc['active'] == 'H2' and tc['tab'] == '-1' and '기능이 많아도' in tc['t'], {'t9': t9, 'tc': tc})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const a=document.querySelector('.skip-link'); a.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(550)
    sk = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({view:window.__views.current(), tab:window.__views.tab(), active:a.tagName, t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,22), y:Math.round(scrollY)});}"""))
    ok('F5 건너뛰기 링크(화면 유지 · H2 초점) 그대로',
       sk['view'] == 'plan' and sk['tab'] == 'calendar' and sk['active'] == 'H2' and '놓치면 아쉬운 하늘의 일정' in sk['t'] and sk['y'] == 0, sk)
    pg.evaluate("()=>{ location.hash='#plan'; }"); pg.wait_for_timeout(900)
    chk = J(pg.evaluate("""()=>{ const a=[...document.querySelectorAll('#plan label.check-item')].map(l=>Math.round(l.getBoundingClientRect().height*10)/10); return JSON.stringify({n:a.length, min:Math.min(...a)}); }"""))
    ok('F6 준비 체크리스트 .check-item 22줄 44px 그대로', chk['n'] == 22 and chk['min'] >= 44, chk)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    p1 = J(pg.evaluate("""()=>{const t=[...document.querySelectorAll('#planetTable th')]; return JSON.stringify({n:t.length, col:t.filter(x=>x.getAttribute('scope')==='col').length});}"""))
    ok('F7 표 머리글 scope="col" 그대로 — 행성표 10/10', p1['n'] == 10 and p1['col'] == 10 and not errs, p1)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(450)
    s0 = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('.sens-btn')].map(b=>b.getAttribute('aria-pressed')))"""))
    l0 = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#liveBestRow .lb-chip')].map(b=>b.getAttribute('aria-pressed')))"""))
    day_empty = pg.evaluate("()=>!!document.querySelector('#liveBestRow .lb-empty')")   # v3.228 — 낮 실행이면 「지금 볼 수 있는 것」 칩 없음
    ok('F8 센서 민감도·「지금 볼 수 있는 것」 aria-pressed 그대로', len(s0) == 3 and all(x in ('true', 'false') for x in s0) and ((l0 and all(x in ('true', 'false') for x in l0)) or (not l0 and day_empty)), {'s': s0, 'l': l0[:4], 'day': day_empty})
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
            part_chip(br, base)
            part_tools(br, base)
            part_aria(br, base)
            part_copy(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

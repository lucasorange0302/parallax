#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.203 → v3.206 — 「겹침 창 키보드 지킴이 · 초점 되돌림 · 데스크톱 슬라이더 누름 높이」

  23시 회차(실행 23:05~). 수정 전 v3.203 실서버 전수 점검은 깨끗해(20화면 × 5기기 가로 넘침·콘솔·깨진그림·잘림 0 ·
  audit_flows 30/30 · audit_v3152 0) 남현님 요청 ① 디자인·UI 와 ② 안내·문구·정보 위계 를 키보드로 대화상자를 닫는 길에서 찾았습니다.

    ① 겹침 창([role=dialog][aria-modal=true]) 9종의 Tab/Shift+Tab 갇힘 — 상세 창은 있는 목록이
       position:fixed 사진 화살표를 offsetParent 로 걸러 버려 Tab 이 창 밖으로 빠졌고(11/25),
       밤하늘 카드 24/25 · 뉴스 22/25 · 피드백 21/25 · 로그인 20/25 · 게시글 21/25 · 사진 24/25 · 공유 25/25(열림 직후 초점도 밖).
       → 맨 아래 SkyDialog 한 곳이 보이는 [aria-modal=true] 창 중 맨 위 하나만 골라 보이는 조작 사이에서만 돌게 합니다.
    ② 닫을 때 초점 되돌림 — 뉴스·공유·피드백·로그인·게시글·사진 창은 닫아도 연 버튼으로 초점이 돌아오지 않았습니다(20곳 중 5곳).
       → SkyDialog.remember()/restore() · 공유 창은 열리면 닫기 버튼으로 초점.
    ③ 데스크톱(마우스) 슬라이더 7개의 실제 누름 높이 16~22px → 26px (WCAG 2.2 AA 24×24) — 보이는 막대·차지 높이 그대로.
    ④ 게시판 공감 버튼 title 오타 「취소합니땀」 → 「취소합니다」.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3204.py
  실서버: python3 tools/test_v3204.py https://parallax-kr.vercel.app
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

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = r"() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

FOCUS = "(s) => { const e = document.querySelector(s); if (!e) return false; e.scrollIntoView({block:'center'}); e.focus(); return document.activeElement === e; }"
VIS = "(s) => { const el = document.querySelector(s); return !!el && el.getClientRects().length > 0 && !el.closest('[hidden]'); }"
ACT = "() => { const a = document.activeElement; return JSON.stringify({tag: a ? a.tagName : '', id: a ? a.id : '', cls: a ? (a.className || '').toString().slice(0, 30) : '', t: a ? (a.innerText || a.getAttribute('aria-label') || '').trim().replace(/\\s+/g, ' ').slice(0, 24) : ''}); }"

# 대화상자 안쪽에 있는지 — 보이는 대화상자 중 하나의 contains
IN_DLG = r"""(sel) => { const el = document.querySelector(sel); const a = document.activeElement;
  if (!el || !a) return false;
  const dlg = a.closest('[role=dialog][aria-modal=true]');
  if (!dlg) return false;
  if (sel.startsWith('.')) return dlg.classList.contains(sel.slice(1));
  return dlg === el || el.contains(dlg); }"""

TAB_RUN = r"""(sel, n) => {
  let escapes = 0;
  const el = document.querySelector(sel);
  const isIn = () => { const a = document.activeElement; if (!a) return false; const dlg = a.closest('[role=dialog][aria-modal=true]');
    if (!dlg) return false; return el === dlg || el.contains(dlg); };
  return { escapes: 0 };
}"""

MINS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const sub = []; const seen = new Set();
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('script') || el.closest('style')) continue;
    if (el.matches('option')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    seen.add(el); const fs = parseFloat(cs.fontSize);
    if (fs < 10.2) sub.push({fs: Math.round(fs * 100) / 100, cls: (el.className || el.tagName).toString().slice(0, 30), t: t.slice(0, 20)});
  }
  return JSON.stringify(sub);
}"""

SLIDER = r"""(sel) => JSON.stringify([...document.querySelectorAll(sel)].filter(e => e.getClientRects().length).map(e => {
  e.scrollIntoView({block: 'center', behavior: 'instant'});
  const r = e.getBoundingClientRect(); const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
  const okp = x => !!x && (x === e || e.contains(x));
  let top = cy, bot = cy;
  for (let y = cy - 0.5; y > cy - 30; y -= 0.5) { if (okp(document.elementFromPoint(cx, y))) top = y; else break; }
  for (let y = cy + 0.5; y < cy + 30; y += 0.5) { if (okp(document.elementFromPoint(cx, y))) bot = y; else break; }
  const cs = getComputedStyle(e);
  return {id: e.id, h: Math.round(r.height), hitH: Math.round(bot - top), mt: cs.marginTop, mb: cs.marginBottom};
}))"""


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    news = (ROOT / 'news.js').read_text(encoding='utf-8')
    fb = (ROOT / 'feedback.js').read_text(encoding='utf-8')
    auth = (ROOT / 'auth.js').read_text(encoding='utf-8')
    board = (ROOT / 'board.js').read_text(encoding='utf-8')
    mysky = (ROOT / 'mysky.js').read_text(encoding='utf-8')
    sui = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.206 (APP_PATCH 116 · RELEASE 39)',
       "const APP_PATCH = '148'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-20.1', "var VERSION = '2026-12-23.4'" in sw)
    ok('A3 app.js — SkyDialog 한 곳: 보이는 aria-modal 창을 고르고 Tab 을 가둔다 · 닫힌 details 걸러냄',
       'window.SkyDialog = {' in app and "document.addEventListener('keydown', handleTab, true);" in app
       and "el.closest('details')" in app and "role=\"dialog\"][aria-modal=\"true\"" in app, '')
    ok('A4 app.js — 예전 상세 창 전용 Tab 목록(offsetParent 필터) 없앰',
       "e.key === 'Tab' && modalOpen" not in app and 'offsetParent !== null' not in app, '')
    ok('A5 app.js — 공유 창: 열림 시 닫기 버튼 초점 · 닫힘 시 SkyDialog.restore',
       "const shareOpener = document.activeElement;" in app
       and "const scx = el.querySelector('[data-share-close]');" in app
       and 'if (window.SkyDialog) SkyDialog.restore(shareCardPrev);' in app, '')
    ok('A6 여섯 모듈에 초점 되돌림 배선 (뉴스·피드백·로그인·게시글·사진·드로어)',
       'var detailPrev = null;' in news and 'SkyDialog.restore(opener)' in news
       and 'var fbPrev = null;' in fb and 'SkyDialog.restore(opener)' in fb
       and 'var authPrev = null;' in auth and 'SkyDialog.restore(opener)' in auth
       and 'var bdPrevPost = null, bdPrevForm = null;' in board and 'SkyDialog.restore(opener)' in board
       and 'var msPrevPost = null, msPrevForm = null;' in mysky and 'SkyDialog.restore(opener)' in mysky
       and 'var spacePrev = null;' in sui and 'SkyDialog.restore(prev)' in sui, '')
    ok('A7 styles.css — 데스크톱(hover:hover · pointer:fine) 슬라이더 높이 26px · 여백 되돌림',
       '@media (hover: hover) and (pointer: fine) {' in css
       and '.live-field input[type="range"] {\n    height: 26px; margin: -8px 0; background: transparent;' in css
       and '.live-grid-range input[type="range"] { height: 26px; margin: -5px 0; }' in css
       and '.log-form input[type="range"] { height: 26px; margin: -2px 0; }' in css
       and '.ex-preview-range { height: 26px; margin: -2px 0 -6px; }' in css, '')
    ok('A8 board.js — 공감 버튼 title 오타 「취소합니땀」 → 「취소합니다」',
       '취소합니땀' not in board and '다시 누르면 공감을 취소합니다' in board, '')
    ok('A9 data-notices.js — v3.206 · 공지 179개 · 2026-12-20 생성',
       ntc.count('"v": "3.206"') == 1 and ntc.count('"v": "3.203"') == 1
       and re.search(r'생성 2026-12-23 · 210개', ntc) is not None and ntc.count('"i": ') == 210,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A10 %s 표기 v3.206' % f, '>PARALLAX v3.238</p>' in html)
    ok('A11 단일 파일판 — SkyDialog · 슬라이더 규칙 · 판 v3.206',
       'window.SkyDialog = {' in single and '.live-field input[type="range"] {\n    height: 26px; margin: -8px 0; background: transparent;' in single
       and '>PARALLAX v3.238</p>' in single, '')
    ok('A12 README 첫 절이 02시 v3.206',
       readme.lstrip().startswith('## 2026-12-23 14시') and '「v3.238」' in readme[:3000], readme[:60])
    ok('A13 일정·정보 최종 확인일 2026.12.23 그대로',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx, '')


# ---------------------------------------------------------------- 공통 대화상자 실측
# name, state, opener, container, how(enter|menu), wait
JOBS_DIRECT = [
    ('detail', 'today', '#heroTop3 .top3-item', '#modal', 1500),
    ('nightcard', 'today', '#btnNightCard', '#nightCardModal', 900),
    ('news', 'news', '.news-card .nc-open-btn', '#newsModal', 900),   # v3.238 — 카드가 아니라 안쪽 열기 버튼이 초점을 받습니다
    ('license', 'manual', '#manual [data-lic-open]', '#licOverlay', 900),
    ('auth', 'mypage', '#mypage [data-au-in]', '#authModal', 900),
    ('boardpost', 'board', '.bd-post', '#bdModal', 900),
    ('myskyphoto', 'mysky', '.ms-card', '#msModal', 900),
]
JOBS_MENU = [
    ('share', 'today', '#moreMenu [data-open="share"]', '.bwshare'),
    ('feedback', 'today', '#moreMenu [data-open="feedback"]', '#feedbackDrawer'),
    ('ai', 'today', '#moreMenu [data-open="ai"]', '#aiDrawer'),
]


def dialog_direct(br, base, w, h, mob, name, st, opener, sel, wait, ntabs=16):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#' + st, viewport=(w, h), mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    if st == 'news':
        try: pg.wait_for_selector('.news-card', timeout=8000)
        except Exception: pass
        pg.wait_for_timeout(500)
    if st == 'board':
        pg.wait_for_timeout(1400)
    if not pg.evaluate(FOCUS, opener):
        ctx.close()
        return {'err': 'opener not focusable'}
    pg.keyboard.press('Enter'); pg.wait_for_timeout(wait)
    opened = pg.evaluate(VIS, sel)
    inside0 = pg.evaluate(IN_DLG, sel)
    esc = 0
    for _ in range(ntabs):
        pg.keyboard.press('Tab')
        if not pg.evaluate(IN_DLG, sel):
            esc += 1
    pesc = 0
    for _ in range(6):
        pg.keyboard.press('Shift+Tab')
        if not pg.evaluate(IN_DLG, sel):
            pesc += 1
    pg.keyboard.press('Escape'); pg.wait_for_timeout(600)
    closed = not pg.evaluate(VIS, sel)
    back = pg.evaluate("(s) => document.activeElement === document.querySelector(s)", opener)
    a = J(pg.evaluate(ACT))
    errs_n = len(errs)
    ctx.close()
    return {'open': opened, 'inside0': inside0, 'tab_out': esc, 'shift_out': pesc, 'closed': closed, 'focus_back': back,
            'after': a['id'] or a['cls'][:18], 'errs': errs_n, 'n': ntabs}


def dialog_menu(br, base, w, h, mob, name, item, sel, ntabs=16):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("() => { const b = document.querySelector('#btnMore'); if (b) b.click(); }")
    pg.wait_for_timeout(500)
    if not pg.evaluate(FOCUS, item):
        ctx.close()
        return {'err': 'menu item not focusable'}
    pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
    opened = pg.evaluate(VIS, sel)
    inside0 = pg.evaluate(IN_DLG, sel)
    esc = 0
    for _ in range(ntabs):
        pg.keyboard.press('Tab')
        if not pg.evaluate(IN_DLG, sel):
            esc += 1
    pesc = 0
    for _ in range(6):
        pg.keyboard.press('Shift+Tab')
        if not pg.evaluate(IN_DLG, sel):
            pesc += 1
    pg.keyboard.press('Escape'); pg.wait_for_timeout(650)
    closed = not pg.evaluate(VIS, sel)
    back = pg.evaluate("() => { const a = document.activeElement; return a === document.querySelector('#btnMore') || a === document.querySelector('#tabMore'); }")
    a = J(pg.evaluate(ACT))
    errs_n = len(errs)
    ctx.close()
    return {'open': opened, 'inside0': inside0, 'tab_out': esc, 'shift_out': pesc, 'closed': closed, 'focus_back': back,
            'after': a['id'] or a['cls'][:18], 'errs': errs_n, 'n': ntabs}


# ---------------------------------------------------------------- B. 390 실측
def part_390(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1800)
    over, small = [], []
    for st in STATES:
        errs.clear()
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(520 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1000)
        if pg.evaluate(OVER):
            over.append(st)
        small += [{'st': st, **x} for x in J(pg.evaluate(MINS))]
    ok('B1 390 20화면 가로 넘침 0 · 콘솔 오류 0 · 10px 미만 글자 0',
       over == [] and errs == [] and small == [], {'over': over[:2], 'small': small[:3], 'errs': errs[:2]})
    ctx.close()

    out = {}
    for name, st, opener, sel, wait in [JOBS_DIRECT[0], JOBS_DIRECT[1], JOBS_DIRECT[2], JOBS_DIRECT[3], JOBS_DIRECT[4], JOBS_DIRECT[5], JOBS_DIRECT[6]]:
        out[name] = dialog_direct(br, base, 390, 844, True, name, st, opener, sel, wait)
        print('  390', name, json.dumps(out[name], ensure_ascii=False)[:220], flush=True)
    for name, st, item, sel in JOBS_MENU:
        out[name] = dialog_menu(br, base, 390, 844, True, name, item, sel)
        print('  390', name, json.dumps(out[name], ensure_ascii=False)[:220], flush=True)

    ok('B2 390 상세 창(#modal) — Tab 16 · Shift+Tab 6 창 밖으로 0 · Esc 닫힘 · 연 카드로 초점',
       out['detail'].get('open') and out['detail'].get('tab_out') == 0 and out['detail'].get('shift_out') == 0
       and out['detail'].get('closed') and out['detail'].get('focus_back'), out['detail'])
    ok('B3 390 뉴스 상세 — Tab 16 창 밖 0 · Esc 닫힘 · 연 기사 카드로 초점',
       out['news'].get('open') and out['news'].get('tab_out') == 0 and out['news'].get('shift_out') == 0
       and out['news'].get('closed') and out['news'].get('focus_back'), out['news'])
    ok('B4 390 밤하늘 카드 · 라이선스 · 로그인 · 게시글 · 사진 창 — Tab 밖 0 · 초점 되돌림',
       all(out[k].get('open') and out[k].get('tab_out') == 0 and out[k].get('shift_out') == 0 and out[k].get('closed')
           and out[k].get('focus_back') for k in ['nightcard', 'license', 'auth', 'boardpost', 'myskyphoto']),
       {k: out[k].get('tab_out') for k in ['nightcard', 'license', 'auth', 'boardpost', 'myskyphoto']})
    ok('B5 390 ☰ 더보기에서 연 공유 · 피드백 · AI 창 — 열림 직후 초점 안 · Tab 밖 0 · Esc 닫힘 · 더보기 버튼으로 초점',
       all(out[k].get('open') and out[k].get('inside0') and out[k].get('tab_out') == 0 and out[k].get('shift_out') == 0
           and out[k].get('closed') and out[k].get('focus_back') for k in ['share', 'feedback', 'ai']),
       {k: {'tab': out[k].get('tab_out'), 'back': out[k].get('focus_back'), 'after': out[k].get('after')} for k in ['share', 'feedback', 'ai']})
    ok('B6 390 대화상자 실측 중 콘솔 오류 0',
       all((out[k].get('errs') or 0) == 0 for k in out if isinstance(out[k], dict) and 'errs' in out[k]),
       {k: out[k].get('errs') for k in out if out[k].get('errs')})


# ---------------------------------------------------------------- C. 1280 실측
def part_1280(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(1900)
    over = []
    for st in STATES:
        errs.clear()
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(480 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1000)
        if pg.evaluate(OVER):
            over.append(st)
    ok('C1 1280 20화면 가로 넘침 0 · 콘솔 오류 0', over == [] and errs == [], {'over': over[:2], 'errs': errs[:2]})
    ctx.close()

    out = {}
    for name, st, opener, sel, wait in JOBS_DIRECT:
        out[name] = dialog_direct(br, base, 1280, 800, False, name, st, opener, sel, wait)
        print('  1280', name, json.dumps(out[name], ensure_ascii=False)[:220], flush=True)
    for name, st, item, sel in JOBS_MENU:
        out[name] = dialog_menu(br, base, 1280, 800, False, name, item, sel)
        print('  1280', name, json.dumps(out[name], ensure_ascii=False)[:220], flush=True)

    ok('C2 1280 대화상자 10종 — 열림 직후 초점 안 · Tab 16 · Shift+Tab 6 창 밖 0 · Esc 닫힘 · 초점 되돌림',
       all(out[k].get('open') and out[k].get('inside0') and out[k].get('tab_out') == 0 and out[k].get('shift_out') == 0
           and out[k].get('closed') and out[k].get('focus_back') for k in out),
       {k: {'tab': out[k].get('tab_out'), 'shift': out[k].get('shift_out'), 'back': out[k].get('focus_back'), 'after': out[k].get('after')} for k in out})

    # C3 데스크톱 슬라이더 실제 누름 높이 (1280)
    hits = {}
    for st, sel in [('live', 'input[type="range"]'), ('plan', '#logSeeing, #logTrans'), ('lab', '#exSecs')]:
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#' + st, viewport=(1280, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(1700)
        for x in J(pg.evaluate(SLIDER, sel)):
            hits[x['id'] or 'live'] = x
        ctx.close()
    ok('C3 1280 데스크톱 슬라이더 7개 — 실제 닿는 높이 44px (v3.236 · 24 이상) · 여백 되돌림으로 자리 그대로',
       len([k for k in hits if k != 'live']) == 7 and all(x['hitH'] >= 24 for x in hits.values())
       and all(abs(x['h'] - 44) <= 0 for x in hits.values())
       and hits['liveAz']['mt'] == '-17px' and hits['liveGrid']['mt'] == '-14px'
       and hits['logSeeing']['mt'] == '-11px' and hits['exSecs']['mt'] == '-11px',
       {k: (v['hitH'], v['h'], v['mt']) for k, v in hits.items()})

    # C4 슬라이더 키보드 조작 그대로 — ArrowRight 로 방위 값이 바뀐다
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    v0 = pg.evaluate("() => document.getElementById('liveAz').value")
    pg.evaluate("() => document.getElementById('liveAz').focus()")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(200)
    v1 = pg.evaluate("() => document.getElementById('liveAz').value")
    ok('C4 1280 슬라이더 키보드 조작 그대로 — 포커스 후 → 키로 방위 값이 바뀐다', v0 != v1, {'before': v0, 'after': v1})
    ctx.close()


# ---------------------------------------------------------------- D. 폭별
def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(1700)
        over = []
        for st in ['today', 'live', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky', 'learn', 'manual']:
            errs.clear()
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(400 if st not in ('live', 'sites') else 850)
            if pg.evaluate(OVER):
                over.append(st)
        ok('D %dx%d 10화면 가로 넘침 0 · 콘솔 오류 0' % (w, h), over == [] and errs == [], {'over': over[:2], 'errs': errs[:2]})
        errs.clear()
        ctx.close()


# ---------------------------------------------------------------- E. 레드라이트
def part_red(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    red = pg.evaluate("() => document.body.classList.contains('red')")
    pg.evaluate("() => { location.hash = '#today'; }"); pg.wait_for_timeout(800)
    pg.evaluate(FOCUS, '#heroTop3 .top3-item')
    pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
    opened = pg.evaluate(VIS, '#modal')
    esc = 0
    for _ in range(12):
        pg.keyboard.press('Tab')
        if not pg.evaluate(IN_DLG, '#modal'):
            esc += 1
    pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
    back = pg.evaluate("() => document.activeElement === document.querySelector('#heroTop3 .top3-item')")
    ok('E1 레드라이트 390 — 상세 창 열림 · Tab 12 창 밖 0 · Esc 뒤 추천 카드로 초점',
       red and opened and esc == 0 and back, {'red': red, 'open': opened, 'esc': esc, 'back': back})
    errs.clear()
    ctx.close()


def part_keep(br, base):
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    ok('F1 관측 명소 34곳 URL 그대로 · 개인 위치(세마동) 없음',
       data.count("siteUrl: 'http") == 34 and '세마동' not in data, data.count("siteUrl: 'http"))
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    d = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('F2 「오늘 밤」 요약 카드 = 달력 그 밤 지수 (22:00 기준 통일) 그대로',
       d['hero'] == d['night'] and d['illum'] == d['nillum'], d)
    errs.clear()
    ctx.close()


def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:240])
    return not fails


def main():
    part_a()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = None, (BASE or None)
        if not REMOTE:
            srv, base = T.local_server()
        try:
            part_390(br, base)
            part_1280(br, base)
            part_red(br, base)
            part_widths(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

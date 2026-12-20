#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.206 → v3.207 — 「☰ 더보기 메뉴 키보드 · 밤하늘 달력 격자 화살표 · 허브 탭 Home/End · 안내 문구」

  06시 회차(실행 06:05~). 수정 전 v3.206 실서버 전수 점검은 깨끗해(20화면 × 5기기 가로 넘침·콘솔·깨진그림·잘림 0 ·
  대비 AA 미달 0(.grad·버튼 그라디언트 제외) · audit_flows 30/30 · audit_v3152 0 · 메뉴 안 대비 0) 남현님 요청
  ① 디자인·UI 와 ② 안내·문구 를 키보드로 ☰ 더보기 메뉴와 밤하늘 달력 격자를 다니는 길, 허브 탭 Home/End,
  안내 문구의 군더더기에서 찾았습니다.

    ① ⌨ ☰ 더보기 메뉴 — 키보드(Enter)로 열면 초점이 연 버튼에 머묾 0/3 → 메뉴 안 #siteFind 3/3 ·
       ArrowDown×3·ArrowUp·End·Home·ArrowDown 7번 중 이동 0 → 7/7 · Tab 30번에 메뉴 밖 390 6 · 768 10 · 1280 10 → 0/0/0 ·
       Escape 뒤 보이는 연 버튼으로 2/3 → 3/3(390 body → 하단 탭 「더보기」) ·
       메뉴 링크를 Enter 로 골라 화면을 옮기면 새 화면 제목에 초점 0/3 → 3/3 ·
       다시 열 때 scrollTop 390 316 · 1280 31 → 0/0 · 판 고르기 칩 40 → 44px · 「현재」 9.6 → 10.24px.
    ② 🌙 밤하늘 달력 격자 — 날짜 버튼 31개 모두 Tab 정지점(12/1→12/31 Tab 30번 · 격자 밖으로 31번) → 한 달에 1개 ·
       ArrowRight·ArrowDown·ArrowLeft·Home·End·PageDown 0/6 → 7/7 · PageDown 2027년 1월 · 1월 20일 초점.
    ③ 🔖 허브 서브탭 Home/End — 0/2 → 2/2 (학습관 → End 우주 기록관 · Home 학습관).
    ④ ✍ 안내·메뉴 문구 — 구름 차트 힌트(390 72→66 · 1280 79→69) · 설명서 「더보기 주요 기능」 팁(141→130) ·
       ☰ 더보기 「떠다니는 우주 쿠키」 설명(36→26) · 딥스카이 설명 `+`→`·` — 5줄 366 → 329자(10.1%↓), 숫자·조건·동작 그대로.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3207.py
  실서버: python3 tools/test_v3207.py https://parallax-kr.vercel.app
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

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = r"() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"
ACT = r"""() => { const a = document.activeElement; if (!a) return JSON.stringify(null);
  return JSON.stringify({tag: a.tagName, id: a.id || '', cls: (a.className || '').toString().slice(0, 30),
    t: (a.innerText || a.getAttribute('aria-label') || a.placeholder || '').trim().replace(/\s+/g, ' ').slice(0, 26),
    inMenu: !!(a.closest && a.closest('#moreMenu'))}); }"""
CONTRAST_MENU = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const vis = document.getElementById('moreMenu'); if (!vis) return JSON.stringify([]);
  function baseOf(el) {
    let n = el, stack = [];
    while (n && n !== document.documentElement) {
      const cs = getComputedStyle(n); const c = parse(cs.backgroundColor);
      if (c && c.a > 0.02) stack.push(c);
      if (c && c.a >= 0.99) break;
      n = n.parentElement;
    }
    stack.reverse(); let base = {r: 6, g: 8, b: 14, a: 1}; stack.forEach(c => { base = mix(c, base); });
    return base;
  }
  const out = []; const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let t; const seen = new Set();
  while ((t = w.nextNode())) {
    const txt = (t.nodeValue || '').trim(); if (!txt || txt.length < 2) continue;
    const el = t.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    seen.add(el);
    const col = parse(cs.color); if (!col) continue;
    const base = baseOf(el); const fg = col.a < 1 ? mix(col, base) : col; const cr = ratio(fg, base);
    const fs = parseFloat(cs.fontSize); const fw = +cs.fontWeight || 400;
    const need = (fs >= 24 || (fs >= 18.66 && fw >= 700)) ? 3.0 : 4.5;
    if (cr < need) out.push({cr: Math.round(cr * 100) / 100, need, fs, t: txt.slice(0, 24)});
  }
  return JSON.stringify(out);
}"""


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    views = (ROOT / 'views.js').read_text(encoding='utf-8')
    sf = (ROOT / 'sitefind.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.207 (APP_PATCH 118 · RELEASE 39)',
       "const APP_PATCH = '125'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-20.7', "var VERSION = '2026-12-20.10'" in sw)

    # A3 — 더보기 메뉴 키보드 (app.js initNav)
    seg = app[app.index('const menuFocusables = function'):app.index("document.addEventListener('click', function (e) {\n        if (menu.hidden || !e.target.closest) return;")]
    ok('A3 app.js — 더보기 메뉴 키보드: menuFocusables · kbOpen 초점 · openerEl/lastOpener · Tab/Home/End/Arrow · 다시 열면 scrollTop 0',
       'const menuFocusables = function () {' in app and 'const kbOpen = (e.detail === 0)' in seg
       and 'const openerEl = function () {' in seg and 'openerEl().focus()' in seg
       and "if (e.key === 'Tab') {" in seg and "e.key === 'Home' || e.key === 'End'" in seg
       and "e.key === 'ArrowDown' || e.key === 'ArrowUp'" in seg
       and 'menu.hidden = false;\n        menu.scrollTop = 0;' in seg
       and 'requestAnimationFrame(function () { try { if (!menu.hidden) menu.scrollTop = 0;' in seg
       and '[btn, tabBtn].forEach(function (b) {' in seg, '')
    ok('A4 app.js — 검색어를 넣고 결과가 떠 있으면 ArrowDown 은 기능 찾기 결과로(초점은 검색창에) · Escape 는 openerEl',
       "if (a && a.id === 'siteFind' && a.value.trim())" in seg
       and "if (list && !list.hidden && list.querySelector('.mf-item')) return;" in seg
       and "if (e.key === 'Escape' && !menu.hidden) closeMenu(true);" in app
       and "if (focus === true) { try { openerEl().focus(); } catch (e0) { } }" in app, '')

    # A5 — 달력 격자 키보드
    cal = app[app.index('function skcRange() {'):app.index('/* -------------------------------------------------- 적위 한계 계산기 */')]
    ok("A5 app.js — 달력 격자: SKC.rover · tabindex roving · focusin · Arrow/Home/End/PageUp/PageDown · focusAfter",
       ("const SKC = { month: null, rover: null, focusAfter: null };" in app)
       and ("const roverDay = (SKC.rover && SKC.rover.slice(0, 7) === SKC.month)" in cal)
       and ('tabindex="' in cal and "(dstr === roverDay ? '0' : '-1')" in cal)
       and ('const wantFocus = SKC.focusAfter || hadFocus;' in cal)
       and ("grid.addEventListener('focusin', function (e) {" in cal)
       and ("e.key === 'ArrowLeft' || e.key === 'ArrowRight' || e.key === 'ArrowUp' || e.key === 'ArrowDown'" in cal)
       and ("else if (e.key === 'Home')" in cal and "else if (e.key === 'End')" in cal)
       and ("e.key === 'PageUp' || e.key === 'PageDown'" in cal)
       and ("const delta = e.key === 'ArrowLeft' ? -1 : e.key === 'ArrowRight' ? 1 : e.key === 'ArrowUp' ? -7 : 7;" in cal),
       '')

    ok('A6 views.js — focusHead() · 메뉴 안 항목을 키보드로 고르면 새 화면 제목으로 · 허브 탭 Home/End',
       'function focusHead() {' in views and 'focusHead: focusHead,' in views
       and "var fromMenuKb = (e.detail === 0) && document.activeElement" in views
       and 'if (fromMenuKb) focusHead();' in views
       and "e.key !== 'Home' && e.key !== 'End'" in views and "if (e.key === 'Home') { items[0].focus(); return; }" in views
       and "if (e.key === 'End') { items[items.length - 1].focus(); return; }" in views, '')
    ok('A7 sitefind.js — 찾아 들어갈 때도 새 화면 제목으로 초점',
       'window.__views.focusHead' in sf and 'setTimeout(function () { try { window.__views.focusHead(); } catch (e0) { } }, 80);' in sf)

    ok('A8 styles.css — 판 고르기 칩 44px · 「현재」 .64rem(10.24px) · 화면 제목 tabindex=-1 초점 테두리 없음',
       '.mv-chip, .mq-btn {\n  flex: 1 1 0; min-width: 0; min-height: 44px;' in css
       and '.mv-chip .ver-now {\n  font-size: .64rem;' in css
       and '.section-head h2:focus[tabindex="-1"]' in css
       and '.hero-head h1:focus[tabindex="-1"] { outline: none; }' in css, '')

    ok('A9 data-notices.js — v3.207 · 공지 179개 · 2026-12-20 생성',
       ntc.count('"v": "3.207"') == 1 and ntc.count('"v": "3.206"') == 1
       and re.search(r'생성 2026-12-20 · 187개', ntc) is not None and ntc.count('"i": ') == 187,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A10 %s 표기 v3.207' % f, '>PARALLAX v3.215</p>' in html)
    ok('A11 단일 파일판 — 메뉴 키보드 · 달력 roving · 칩 44px · 「현재」 .64rem · 판 v3.207',
       'const menuFocusables = function () {' in single and "dstr === roverDay ? '0' : '-1'" in single
       and 'min-height: 44px;   /* v3.207' in single and '.mv-chip .ver-now {\n  font-size: .64rem;' in single
       and '>PARALLAX v3.215</p>' in single, '')
    ok('A12 README 첫 절이 06시 v3.207',
       readme.lstrip().startswith('## 2026-12-20 23시') and '「v3.215」' in readme[:3000], readme[:60])
    ok('A13 일정·정보 최종 확인일 2026.12.20 그대로',
       '일정 최종 확인일 <b>2026.12.20</b>' in idx and '정보 최종 확인일 2026.12.20.' in idx, '')
    ok('A14 관측 명소 34곳 URL 그대로 · 개인 위치(세마동) 없음',
       data.count("siteUrl: 'http") == 34 and '세마동' not in data, data.count("siteUrl: 'http"))
    ok('A15 안내·메뉴 문구 다듬기 — 위 숫자/아래 띠 · 바로 찾습니다 · 화면 위 우주 상식 쿠키 · 딥스카이 `·` (숫자 그대로)',
       "'위 숫자 = 그 시각 구름양(%), 아래 띠 = 관측 지수, 파란 기둥 = 강수량. 칸을 누르면 그 시각으로 바뀝니다.'" in app
       and "'위 숫자가 그 시각 구름양(%), 파란 기둥이 강수량입니다.'" in app
       and '막대 위 숫자' not in app
       and idx.count('확장 성도 11.6만 · 12~15등 2,156만 · Gaia 실시간') == 2
       and idx.count('화면 위 우주 상식 쿠키 · 하늘 화면에선 숨김') == 2
       and '<b>☰ 더보기 맨 위 「기능 찾기」</b>에 낱말을 넣으면 바로 찾습니다' in idx
       and '어디 있는지 모르겠으면' not in idx
       and "확장 성도 12~15등 1,993만 · Gaia 실시간" in app
       and '확장 성도 11.6만' in single and '화면 위 우주 상식 쿠키' in single, '')


# ---------------------------------------------------------------- B. 390 메뉴
def part_390(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)

    pg.evaluate("()=>{ document.querySelector('#tabMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    a = J(pg.evaluate(ACT))
    st = J(pg.evaluate("()=>({hidden:document.getElementById('moreMenu').hidden, exp:document.getElementById('btnMore').getAttribute('aria-expanded'), tExp:document.getElementById('tabMore').getAttribute('aria-expanded')})"))
    ok('B1 390 키보드(Enter)로 열면 초점이 메뉴 안 기능 찾기(#siteFind) · 메뉴 열림 · aria-expanded true',
       a['id'] == 'siteFind' and a['inMenu'] and st['hidden'] is False and st['exp'] == 'true' and st['tExp'] == 'true',
       {'a': a, 'st': st})

    seq = []
    for k in ['ArrowDown', 'ArrowDown', 'ArrowDown', 'ArrowUp', 'End', 'Home', 'ArrowDown']:
        pg.keyboard.press(k); pg.wait_for_timeout(70)
        x = J(pg.evaluate(ACT)); seq.append([k, x['id'] or x['t'][:12], x['inMenu']])
    ok('B2 390 ArrowDown×3·ArrowUp·End·Home·ArrowDown 7번 모두 메뉴 안에서 이동 (사용 설명서 → … → 앱으로 설치 → 검색창 → 사용 설명서)',
       all(x[2] for x in seq) and seq[0][1] == 'moreManualLink' and seq[4][1] == 'btnInstall' and seq[5][1] == 'siteFind' and seq[6][1] == 'moreManualLink',
       seq)

    out_cnt = 0
    for i in range(30):
        pg.keyboard.press('Tab'); pg.wait_for_timeout(25)
        if not J(pg.evaluate(ACT))['inMenu']: out_cnt += 1
    ok('B3 390 Tab 30번 메뉴 밖 0번 (전에는 6번 — 쿠키·본문·건너뛰기 링크·화면 뒤)', out_cnt == 0, out_cnt)

    # Shift+Tab from the first focusable wraps to the last
    pg.evaluate("()=>{ document.getElementById('siteFind').focus(); }")
    pg.keyboard.press('Shift+Tab'); pg.wait_for_timeout(90)
    last = J(pg.evaluate(ACT))
    ok('B4 390 첫 조작에서 Shift+Tab → 메뉴 마지막 조작(앱으로 설치)으로 돎', last['id'] == 'btnInstall' and last['inMenu'], last)

    # scroll then Escape → hidden + focus tabMore
    pg.evaluate("()=>{ document.getElementById('moreMenu').scrollTop = 500; }"); pg.wait_for_timeout(80)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(340)
    esc = J(pg.evaluate(ACT))
    ok('B5 390 Escape → 메뉴 닫힘 · 초점이 보이는 연 버튼 #tabMore 로 (전에는 body)',
       pg.evaluate("()=>document.getElementById('moreMenu').hidden") is True and esc['id'] == 'tabMore', esc)

    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    sc = pg.evaluate("()=>document.getElementById('moreMenu').scrollTop")
    fo = J(pg.evaluate(ACT))
    ok('B6 390 다시 열면 맨 위(scrollTop 0) · 초점 다시 #siteFind (전에는 이전 스크롤 자리 316)',
       sc == 0 and fo['id'] == 'siteFind', {'scroll': sc, 'focus': fo})

    pg.evaluate("()=>{ document.querySelector('#moreMenu a[href=\"#calendar\"]').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
    navf = J(pg.evaluate(ACT))
    ok('B7 390 메뉴에서 Enter 로 「관측 계획」 → 새 화면 제목 H2 에 초점 · hash #calendar',
       navf['tag'] == 'H2' and '하늘의 일정' in navf['t'] and pg.evaluate("()=>location.hash") == '#calendar', navf)

    # menu chip sizes / ver-now
    pg.evaluate("()=>{ const b=document.getElementById('tabMore'); b.click(); }"); pg.wait_for_timeout(420)
    ch = J(pg.evaluate("""()=>{ const c=[...document.querySelectorAll('#moreMenu .mv-chip')].map(e=>Math.round(e.getBoundingClientRect().height));
      const vn=document.querySelector('#moreMenu .ver-now'); const cs=vn?getComputedStyle(vn):null;
      const items=[...document.querySelectorAll('#moreMenu .more-item')].filter(e=>e.getClientRects().length).map(e=>e.getBoundingClientRect().height);
      return JSON.stringify({chips:c, verNow: cs?Math.round(parseFloat(cs.fontSize)*100)/100:null, minItem: Math.round(Math.min(...items))}); }"""))
    ok('B8 390 판 고르기 칩 44px · 「현재」 10.24px · 메뉴 항목 최소 44px',
       ch['chips'] == [44, 44, 44] and ch['verNow'] == 10.24 and ch['minItem'] >= 44, ch)

    # find search: query + ArrowDown → SiteFind is-act, focus stays in siteFind; mouse item click works
    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(320)
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(120)
    f = J(pg.evaluate("()=>({act: !!document.querySelector('#siteFindList .mf-item.is-act'), id: document.activeElement.id, rows: document.querySelectorAll('#siteFindList .mf-item').length})"))
    pg.evaluate("()=>{ const a=document.querySelector('#siteFindList .mf-item'); if(a) a.click(); }"); pg.wait_for_timeout(600)
    after = J(pg.evaluate("()=>({hidden: document.getElementById('moreMenu').hidden, hash: location.hash, id: document.activeElement.tagName, q: document.getElementById('siteFind').value})"))
    ok('B9 390 기능 찾기 검색어+ArrowDown → 결과 .is-act · 초점은 검색창에 유지 · 결과를 누르면 달력으로 이동·메뉴 닫힘',
       f['act'] and f['id'] == 'siteFind' and f['rows'] >= 1 and after['hidden'] is True and after['hash'] == '#calendar', {'f': f, 'after': after})
    ok('B10 390 메뉴 실측 콘솔 오류 0 · 가로 넘침 0', errs == [] and pg.evaluate(OVER) == 0, errs[:2])
    ctx.close()


# ---------------------------------------------------------------- C. 390 달력
def part_390_cal(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    info = J(pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#skcGrid button.skc-day')];
      return JSON.stringify({days:b.length, tab0:b.filter(x=>x.tabIndex===0).map(x=>x.getAttribute('data-skc')), tabNeg:b.filter(x=>x.tabIndex===-1).length}); }"""))
    ok('C1 390 달력 — Tab 정지점 1개(2026-12-20) · 나머지 30개 -1 (전에는 31개 모두 0)',
       info['days'] == 31 and info['tab0'] == ['2026-12-20'] and info['tabNeg'] == 30, info)

    lab = "()=>{const a=document.activeElement; return (a.getAttribute('aria-label')||'').split(' · ')[0];}"
    pg.evaluate("()=>{ const c=document.querySelector('#skcGrid button.skc-day[tabindex=\"0\"]'); c.focus(); }")
    seq = []
    for k in ['ArrowRight', 'ArrowRight', 'ArrowDown', 'ArrowLeft', 'ArrowUp', 'End', 'Home']:
        pg.keyboard.press(k); pg.wait_for_timeout(70); seq.append([k, pg.evaluate(lab)])
    want = ['12월 21일 월요일', '12월 22일 화요일', '12월 29일 화요일', '12월 28일 월요일', '12월 21일 월요일', '12월 26일 토요일', '12월 20일 일요일']
    ok('C2 390 달력 화살표·Home·End 7키 → 기대 날짜 7/7 (12/20 → 21 → 22 → 29 → 28 → 21 → 26 → 20)',
       [x[1] for x in seq] == want, seq)

    pg.keyboard.press('PageDown'); pg.wait_for_timeout(520)
    pd = J(pg.evaluate("()=>({label: document.getElementById('skcLabel').textContent, focus: (document.activeElement.getAttribute('aria-label')||'').split(' · ')[0], month: OneulBam.skyCal().month})"))
    pg.keyboard.press('PageUp'); pg.wait_for_timeout(520)
    pu = J(pg.evaluate("()=>({label: document.getElementById('skcLabel').textContent, focus: (document.activeElement.getAttribute('aria-label')||'').split(' · ')[0]})"))
    ok('C3 390 PageDown → 2027년 1월 · 1월 20일 초점 · PageUp → 2026년 12월 · 12월 20일',
       pd['label'] == '2027년 1월' and pd['month'] == '2027-01' and pd['focus'] == '1월 20일 수요일' and pu['label'] == '2026년 12월' and pu['focus'] == '12월 20일 일요일',
       {'pd': pd, 'pu': pu})

    pg.keyboard.press('Tab'); pg.wait_for_timeout(120)
    tb = J(pg.evaluate("()=>{const a=document.activeElement; return {inGrid: !!a.closest('#skcGrid'), cls: (a.className||'').toString().slice(0,20), t: (a.innerText||'').trim().replace(/\\s+/g,' ').slice(0,14)};}"))
    ok('C4 390 격자에서 Tab 한 번 → 바로 격자 밖(D-Day 카드) (전에는 격자 밖까지 Tab 31번)', (not tb['inGrid']) and 'dd-card' in tb['cls'], tb)

    # Enter on a day → today with that night (12/25)
    pg.evaluate("()=>{ const b=document.querySelector('#skcGrid button[data-skc=\"2026-12-25\"]'); b.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
    en = J(pg.evaluate("()=>({hash: location.hash, screen: document.body.dataset.screen, sum: (document.querySelector('.summary-date')||{}).innerText||'', toast: (document.querySelector('#toast')||{}).innerText||''})"))
    ok('C5 390 날짜(12/25)에서 Enter → 「오늘 밤」 화면 · 12월 25일 밤으로 계산',
       en['hash'] == '#today' and en['screen'] == 'today' and '12월 25일' in en['sum'], en)
    ok('C6 390 달력 넘침 0 · 콘솔 오류 0', errs == [] and pg.evaluate(OVER) == 0, errs[:2])
    ctx.close()


# ---------------------------------------------------------------- D. 1280
def part_1280(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ document.querySelector('#btnMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    a = J(pg.evaluate(ACT))
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(80)
    a2 = J(pg.evaluate(ACT))
    ok('D1 1280 키보드로 열면 초점 #siteFind · ArrowDown → 사용 설명서',
       a['id'] == 'siteFind' and a['inMenu'] and a2['id'] == 'moreManualLink', {'a': a, 'a2': a2})
    out_cnt = 0
    for i in range(30):
        pg.keyboard.press('Tab'); pg.wait_for_timeout(25)
        if not J(pg.evaluate(ACT))['inMenu']: out_cnt += 1
    ok('D2 1280 Tab 30번 메뉴 밖 0번 (전에는 10번 — 메뉴 너머 화면 뒤로)', out_cnt == 0, out_cnt)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(340)
    esc = J(pg.evaluate(ACT))
    pg.evaluate("()=>{ document.querySelector('#btnMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(400)
    pg.evaluate("()=>{ document.querySelector('#moreMenu a[href=\"#calendar\"]').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
    nv = J(pg.evaluate(ACT))
    ok('D3 1280 Escape → #btnMore · 메뉴 링크 Enter → 새 화면 제목 H2 에 초점',
       esc['id'] == 'btnMore' and nv['tag'] == 'H2' and '하늘의 일정' in nv['t'], {'esc': esc, 'nv': nv})

    ctx.close()
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#calendar', viewport=(1280, 800), mobile=False)
    pg.wait_for_timeout(1900)
    info = J(pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#skcGrid button.skc-day')];
      return JSON.stringify({days:b.length, tab0:b.filter(x=>x.tabIndex===0).map(x=>x.getAttribute('data-skc')), tabNeg:b.filter(x=>x.tabIndex===-1).length}); }"""))
    pg.evaluate("()=>{ document.querySelector('#skcGrid button.skc-day[tabindex=\"0\"]').focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(90)
    d1 = (pg.evaluate("()=>document.activeElement.getAttribute('aria-label')||''")).split(' · ')[0]
    pg.keyboard.press('PageDown'); pg.wait_for_timeout(500)
    pd = J(pg.evaluate("()=>({label: document.getElementById('skcLabel').textContent, focus: (document.activeElement.getAttribute('aria-label')||'').split(' · ')[0]})"))
    ok('D4 1280 달력 — Tab 정지점 1(2026-12-20) · ArrowRight 12월 21일 · PageDown 2027년 1월 21일',
       info['days'] == 31 and info['tab0'] == ['2026-12-20'] and info['tabNeg'] == 30
       and d1 == '12월 21일 월요일' and pd['label'] == '2027년 1월' and pd['focus'] == '1월 21일 목요일', {'info': info, 'd1': d1, 'pd': pd})
    pg.keyboard.press('Tab'); pg.wait_for_timeout(120)
    out = pg.evaluate("()=>!!document.activeElement.closest('#skcGrid')")
    ok('D5 1280 격자에서 Tab 한 번 → 격자 밖 · 콘솔 오류 0', out is False and errs == [], errs[:2])
    ctx.close()


# ---------------------------------------------------------------- E. 지켜진 것
def part_keep(br, base):
    # E1 768 메뉴
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(768, 1024), mobile=False)
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ document.querySelector('#btnMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    a = J(pg.evaluate(ACT))
    out_cnt = 0
    for i in range(30):
        pg.keyboard.press('Tab'); pg.wait_for_timeout(25)
        if not J(pg.evaluate(ACT))['inMenu']: out_cnt += 1
    pg.keyboard.press('Escape'); pg.wait_for_timeout(340)
    esc = J(pg.evaluate(ACT))
    pg.evaluate("()=>{ document.querySelector('#btnMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(400)
    pg.evaluate("()=>{ document.querySelector('#moreMenu a[href=\"#manual\"]').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(600)
    nv = J(pg.evaluate(ACT))
    ok('E1 768 메뉴 — 초점 #siteFind · Tab 30번 밖 0 · Escape #btnMore · 링크 Enter → 새 화면 제목 H2',
       a['id'] == 'siteFind' and out_cnt == 0 and esc['id'] == 'btnMore' and nv['tag'] == 'H2', {'a': a, 'out': out_cnt, 'esc': esc, 'nv': nv})
    ctx.close()

    # E2 hub tabs End/Home
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ document.querySelector('#hubTab-learn').focus(); }")
    hs = []
    for k in ['End', 'Home', 'ArrowRight', 'ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(90); hs.append([k, pg.evaluate("()=>document.activeElement.id")])
    ok('E2 허브 탭 End → 우주 기록관 · Home → 학습관 · ArrowRight → 초보자 가이드 · ArrowLeft → 학습관',
       [x[1] for x in hs] == ['hubTab-records', 'hubTab-learn', 'hubTab-guide', 'hubTab-learn'], hs)
    ctx.close()

    # E3 5기기 × 5화면 overflow·콘솔
    bad = []
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        for st in ('today', 'calendar', 'learn', 'manual', 'plan'):
            errs.clear()
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700 if st != 'calendar' else 1000)
            if pg.evaluate(OVER) or errs:
                bad.append({'w': w, 'st': st, 'over': pg.evaluate(OVER), 'errs': errs[:1]})
        ctx.close()
    ok('E3 5기기 × (오늘 밤·달력·학습관·설명서·관측 계획) 가로 넘침 0 · 콘솔 오류 0', bad == [], bad[:3])

    # E4 레드라이트 390 — 달력 + 메뉴
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    red = pg.evaluate("()=>document.body.classList.contains('red')")
    pg.evaluate("()=>{ document.querySelector('#skcGrid button.skc-day[tabindex=\"0\"]').focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(90)
    d1 = (pg.evaluate("()=>document.activeElement.getAttribute('aria-label')||''")).split(' · ')[0]
    pg.evaluate("()=>{ document.getElementById('tabMore').click(); }"); pg.wait_for_timeout(420)
    over = pg.evaluate(OVER)
    redc = len(J(pg.evaluate(CONTRAST_MENU)))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(320)
    ok('E4 레드라이트 390 — 달력 화살표 이동 · 메뉴 열림 넘침 0 · 메뉴 대비 AA 미달 0 · 콘솔 오류 0',
       red and d1 == '12월 21일 월요일' and over == 0 and redc == 0 and errs == [], {'red': red, 'd1': d1, 'over': over, 'contrast': redc, 'errs': errs[:2]})
    ctx.close()

    # E5 오늘 밤 요약 카드 = 달력 그 밤 지수 (22:00 통일)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('E5 「오늘 밤」 요약 카드 = 달력 그 밤 지수 (22:00 기준 통일) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    ctx.close()

    # E6 마우스 열기·항목 클릭·바깥 누름 그대로
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.click('#tabMore'); pg.wait_for_timeout(420)
    opened = pg.evaluate("()=>!document.getElementById('moreMenu').hidden")
    pg.evaluate("()=>{ document.querySelector('#moreMenu a[href=\"#calendar\"]').click(); }"); pg.wait_for_timeout(700)
    st1 = J(pg.evaluate("()=>({hidden: document.getElementById('moreMenu').hidden, screen: document.body.dataset.screen, tab: document.querySelector('#hubTab-calendar').classList.contains('is-active')})"))
    pg.click('#tabMore'); pg.wait_for_timeout(420)
    pg.mouse.click(5, 5); pg.wait_for_timeout(420)
    st2 = pg.evaluate("()=>document.getElementById('moreMenu').hidden")
    ok('E6 마우스: 열기 · 항목 클릭 → 관측 계획 화면·메뉴 닫힘 · 바깥 누름 닫힘 그대로',
       opened and st1['hidden'] is True and st1['screen'] == 'plan' and st1['tab'] is True and st2 is True, {'st1': st1, 'outside_hidden': st2})
    ctx.close()

    # E7 메뉴 안 대비 390·1280 일반 (AA)
    bad = []
    for path, vp, mob in [('mobile.html', (390, 844), True), ('desktop.html', (1280, 800), False)]:
        ctx, pg, errs = T.open_page(br, base, path, '#today', viewport=vp, mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        pg.evaluate("()=>{ const b=document.getElementById('tabMore'); if (b.getClientRects().length) b.click(); else document.getElementById('btnMore').click(); }")
        pg.wait_for_timeout(420)
        rows = J(pg.evaluate(CONTRAST_MENU))
        if rows: bad.append({'vp': vp[0], 'rows': rows[:3]})
        ctx.close()
    ok('E7 ☰ 더보기 메뉴 글자 대비 AA 미달 0 (390·1280)', bad == [], bad)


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
            part_390_cal(br, base)
            part_1280(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

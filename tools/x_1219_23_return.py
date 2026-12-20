#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.203/v3.204 — 대화상자를 닫으면 연 버튼으로 초점이 돌아오는지 실측(키보드 Enter 로 열기)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'before'
if MODE == 'before':
    BASE = 'https://parallax-kr.vercel.app'; srv = None
else:
    srv, BASE = T.local_server()

OUT = pathlib.Path('/workspace/tmp/v3204_probe'); OUT.mkdir(parents=True, exist_ok=True)

# name, state, opener css selector, container selector
JOBS = [
    ('detail', 'today', '#heroTop3 .top3-item', '#modal'),
    ('nightcard', 'today', '#btnNightCard', '#nightCardModal'),
    ('news', 'news', '.news-card', '#newsModal'),
    ('license', 'manual', '#manual [data-lic-open]', '#licOverlay'),
    ('auth', 'mypage', '#mypage [data-au-in]', '#authModal'),
    ('boardpost', 'board', '.bd-post', '#bdModal'),
    ('myskyphoto', 'mysky', '.ms-card', '#msModal'),
]

MENU_JOBS = [
    ('share', 'today', '#moreMenu [data-open="share"]', '.bwshare'),
    ('feedback', 'today', '#moreMenu [data-open="feedback"]', '#feedbackDrawer'),
    ('ai', 'today', '#moreMenu [data-open="ai"]', '#aiDrawer'),
]

ACT = """() => { const a = document.activeElement; return JSON.stringify({tag: a ? a.tagName : '', id: a ? a.id : '', cls: a ? (a.className || '').toString().slice(0, 30) : '', t: a ? (a.innerText || a.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 22) : ''}); }"""

FOCUS = """(s) => { const e = document.querySelector(s); if (!e) return false; e.scrollIntoView({block:'center'}); e.focus(); return document.activeElement === e; }"""
VIS = """(s) => { const el = document.querySelector(s); return !!el && el.getClientRects().length > 0 && !el.closest('[hidden]'); }"""

def run(br, w, h, mob):
    out = {}
    for name, st, opener, sel in JOBS:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#' + st, viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        if st == 'news':
            try: pg.wait_for_selector('.news-card', timeout=8000)
            except Exception: pass
            pg.wait_for_timeout(500)
        if st == 'board':
            pg.wait_for_timeout(1500)
        ok = pg.evaluate(FOCUS, opener)
        if not ok:
            out[name + '_' + str(w)] = {'err': 'opener not found'}
            print('%-11s %4d ERR opener' % (name, w), flush=True); ctx.close(); continue
        pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
        isopen = pg.evaluate(VIS, sel)
        pg.keyboard.press('Escape'); pg.wait_for_timeout(600)
        closed = not pg.evaluate(VIS, sel)
        a = json.loads(pg.evaluate(ACT))
        back = pg.evaluate("(s) => document.activeElement === document.querySelector(s)", opener)
        out[name + '_' + str(w)] = {'open': isopen, 'closed': closed, 'after': a, 'focus_back': back}
        print('%-11s %4d | open=%s closed=%s | focus back to opener=%s (%s)' % (name, w, isopen, closed, back, a['id'] or a['cls'][:18] or a['tag']), flush=True)
        ctx.close()

    for name, st, itemSel, sel in MENU_JOBS:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#' + st, viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        okb = pg.evaluate("() => { const b = document.querySelector('#btnMore'); if (!b) return false; b.click(); return true; }")
        pg.wait_for_timeout(500)
        oki = pg.evaluate(FOCUS, itemSel)
        if not oki:
            out[name + '_' + str(w)] = {'err': 'menu item not focusable', 'btnMore': okb}
            print('%-11s %4d ERR menu item' % (name, w), flush=True); ctx.close(); continue
        pg.keyboard.press('Enter'); pg.wait_for_timeout(800)
        isopen = pg.evaluate(VIS, sel)
        pg.keyboard.press('Escape'); pg.wait_for_timeout(600)
        closed = not pg.evaluate(VIS, sel)
        a = json.loads(pg.evaluate(ACT))
        back = pg.evaluate("() => { const a = document.activeElement; return a === document.querySelector('#btnMore') || a === document.querySelector('#tabMore'); }")
        out[name + '_' + str(w)] = {'open': isopen, 'closed': closed, 'after': a, 'focus_back_btnMore': back}
        print('%-11s %4d | open=%s closed=%s | focus back to 더보기 버튼=%s (%s)' % (name, w, isopen, closed, back, a['id'] or a['cls'][:18] or a['tag']), flush=True)
        ctx.close()
    return out

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    res.update(run(br, 1280, 800, False))
    res.update(run(br, 390, 844, True))
    br.close()
if srv: srv.shutdown()
(OUT / ('return_%s.json' % MODE)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.203 실서버 — 대화상자별 키보드 초점 실측(열림 직후·Tab 25·Shift+Tab 5·Esc 뒤 복귀)."""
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

# name, state, open js (must click the opener element / call API), container selector
JOBS = [
    ('detail', 'today', "() => { const e = document.querySelector('#heroTop3 .top3-item'); if (e) e.click(); }", '#modal'),
    ('nightcard', 'today', "() => { const b = document.querySelector('#btnNightCard'); if (b) b.click(); }", '#nightCardModal'),
    ('news', 'news', "() => { const c = document.querySelector('.news-card'); if (c) c.click(); }", '#newsModal'),
    ('license', 'manual', "() => { const b = document.querySelector('#manual [data-lic-open]'); if (b) b.click(); }", '#licOverlay'),
    ('share', 'today', "() => { window.OneulBam.shareCard(); }", '.bwshare'),
    ('feedback', 'today', "() => { const b = document.querySelector('[data-open=feedback]'); if (b) b.click(); }", '#feedbackDrawer'),
    ('auth', 'mypage', "() => { const b = [...document.querySelectorAll('#mypage button, #mypage a')].find(x => /로그인/.test(x.innerText)); if (b) b.click(); }", '#authModal'),
    ('boardpost', 'board', "() => { const c = document.querySelector('#boardList .bd-post, #board .bd-post, .bd-post'); if (c) c.click(); }", '#bdModal'),
    ('myskyphoto', 'mysky', "() => { const c = document.querySelector('#msGrid .ms-card, .ms-card, .ms-photo'); if (c) c.click(); }", '#msModal'),
]

STATE = r"""(sel) => {
  const el = document.querySelector(sel);
  const a = document.activeElement;
  const vis = el && !el.hidden && getComputedStyle(el).display !== 'none' && el.getBoundingClientRect().width > 0;
  return JSON.stringify({
    open: !!vis,
    active: a ? { tag: a.tagName, id: a.id || '', cls: (a.className || '').toString().slice(0, 30),
      t: (a.innerText || a.getAttribute('aria-label') || a.getAttribute('placeholder') || '').trim().replace(/\s+/g, ' ').slice(0, 24) } : null,
    inside: !!(el && a && (el === a || el.contains(a))),
    role: el ? (el.getAttribute('role') || (el.querySelector('[role=dialog]') ? 'child-dialog' : '')) : ''
  });
}"""

def run(pg):
    return json.loads(pg.evaluate(STATE, None))

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(1280, 800, False), (390, 844, True)]:
        for name, st, openjs, sel in JOBS:
            ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#' + st, viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1500)
            if st == 'news':
                try: pg.wait_for_selector('.news-card', timeout=8000)
                except Exception: pass
                pg.wait_for_timeout(600)
            if st == 'board':
                pg.wait_for_timeout(1800)
            # focus opener first (keyboard path)
            opened = pg.evaluate(openjs)
            pg.wait_for_timeout(2200 if name == 'detail' else 900)
            if name == 'detail':
                pg.wait_for_timeout(1200)
            s0 = pg.evaluate(STATE, sel)
            s0 = json.loads(s0)
            # Tab 25
            esc_tab = 0; seq = []
            for i in range(25):
                pg.keyboard.press('Tab')
                a = json.loads(pg.evaluate(STATE, sel))
                seq.append((a['active'] or {}).get('id') or (a['active'] or {}).get('cls', '')[:16] or (a['active'] or {}).get('tag', ''))
                if not a['inside']: esc_tab += 1
            # Shift+Tab 6
            esc_shift = 0
            for i in range(6):
                pg.keyboard.press('Shift+Tab')
                a = json.loads(pg.evaluate(STATE, sel))
                if not a['inside']: esc_shift += 1
            pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
            sa = json.loads(pg.evaluate(STATE, sel))
            rec = {'open': s0['open'], 'focus_inside_on_open': s0['inside'], 'active_on_open': s0['active'],
                   'tab_escape_25': esc_tab, 'shift_tab_escape_6': esc_shift,
                   'closed_by_esc': not sa['open'], 'focus_after_close': sa['active'], 'inside_after_close': sa['inside'],
                   'seq_head': seq[:12]}
            res['%s_%d' % (name, w)] = rec
            print('%-10s %4d | open=%s inOnOpen=%s | Tab-out %2d/25 | S-Tab-out %d/6 | escClosed=%s | after=%s' % (
                name, w, s0['open'], s0['inside'], esc_tab, esc_shift, not sa['open'],
                ((sa['active'] or {}).get('id') or (sa['active'] or {}).get('cls', '')[:16] or (sa['active'] or {}).get('tag') or '')), flush=True)
            ctx.close()
    br.close()
if srv: srv.shutdown()
(OUT / ('dialog2_%s.json' % MODE)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE')

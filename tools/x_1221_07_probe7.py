#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 — 데스크톱 호버 피드백 실측(화면 안으로 스크롤한 뒤 hover)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
CASES = [
    ('today', ['.btn', '.summary-card .btn', '.hour-obj', '.qa-btn', '.top3-item', '.dd-card']),
    ('catalog', ['.cat-tab', '.chip', '.obj-card']),
    ('sites', ['.chip', '.site-card', '.krl-item', '#krTop .kr-top']),
    ('learn', ['.learn-tab', '.lu-card', '.lunit']),
    ('news', ['.news-card', '.hub-tab', '.nt-card']),
    ('calendar', ['.skc-day', '.dd-card']),
    ('board', ['.chip', '.bd-card']),
    ('plan', ['.check-item']),
    ('manual', ['.mn-tab', '.mn-cat']),
    ('mypage', ['.mp-card', '.mp-tab, [data-mp-tab]']),
    ('glossary', ['.chip', '.gl-item']),
    ('lab', ['.lab-tab']),
]

CSS_OF = """(sel) => {
  const els=[...document.querySelectorAll(sel)].filter(e=>!e.closest('[hidden]') && e.getBoundingClientRect().width>2);
  const el=els[0]; if(!el) return null;
  const cs=getComputedStyle(el);
  return {bg:cs.backgroundColor, bc:cs.borderColor, col:cs.color, tr:cs.transform, sh:cs.boxShadow.slice(0,40), out:cs.outlineColor, td:cs.transitionDuration.split(',')[0].trim(), op:cs.opacity};
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    for st, sels in CASES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(900 if st not in ('news',) else 1200)
        for s in sels:
            loc = pg.locator(s).filter(has_not=pg.locator('[hidden]')).first
            try:
                loc.scroll_into_view_if_needed(timeout=2500)
                pg.wait_for_timeout(120)
                box = loc.bounding_box()
                if not box or box['width'] < 2:
                    print('HOVER', st, s, 'absent'); continue
                before = loc.evaluate("(el)=>{ const cs=getComputedStyle(el); return {bg:cs.backgroundColor, bc:cs.borderColor, col:cs.color, tr:cs.transform, sh:cs.boxShadow.slice(0,40), td:cs.transitionDuration.split(',')[0].trim()}; }")
                cx, cy = box['x'] + box['width'] / 2, box['y'] + box['height'] / 2
                pg.mouse.move(cx, cy); pg.wait_for_timeout(320)
                after = loc.evaluate("(el)=>{ const cs=getComputedStyle(el); return {bg:cs.backgroundColor, bc:cs.borderColor, col:cs.color, tr:cs.transform, sh:cs.boxShadow.slice(0,40)}; }")
                ch = [k for k in ('bg', 'bc', 'col', 'tr', 'sh') if before[k] != after.get(k)]
                print('HOVER %-8s %-22s changes=%-18s dur=%s' % (st, s, ','.join(ch) or 'NONE', before['td']))
                pg.mouse.move(2, 2); pg.wait_for_timeout(120)
            except Exception as e:
                print('HOVER', st, s, 'ERR', str(e)[:60])
    ctx.close()
    br.close()

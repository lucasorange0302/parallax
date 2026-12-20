#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 후보 탐색 7 — 1280 호버 반응 없는 누를 수 있는 카드/줄."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    rows = [('today', '.target-item'), ('today', '.top3-item'), ('today', '.hour-obj'), ('today', '.qa-btn'),
            ('calendar', '.skc-day'), ('calendar', '.dd-card'), ('calendar', '.ev-card, .event-body, .ev-item'),
            ('sites', '.krl-item'), ('sites', '.site-card'), ('sites', '.kr-top'),
            ('catalog', '.obj-card'), ('news', '.news-card'), ('board', '.bd-post'), ('learn', '.lu-fonts button'),
            ('learn', '.learn-unit-head'), ('records', '.rec-head'), ('notices', '.nt-card'), ('notices', '.nt-chip'),
            ('plan', '.check-item')]
    for st, sel in rows:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st); pg.wait_for_timeout(950)
        r = pg.evaluate("""(sel)=>{ const e=document.querySelector(sel); if(!e) return null; e.setAttribute('data-hprobe','1'); e.scrollIntoView({block:'center'}); const cs=getComputedStyle(e);
          const o={cls:(e.className||'').toString().slice(0,26), tag:e.tagName, cur:cs.cursor, td:cs.transitionDuration};
          for (const p of ['backgroundColor','borderColor','color','boxShadow','transform','opacity','filter']) o['b_'+p]=cs[p];
          return o; }""", sel)
        if not r:
            print('  %-10s %-24s (없음)' % (st, sel)); continue
        pg.evaluate("(sel)=>{ const e=document.querySelector(sel); e.setAttribute('data-hprobe','1'); }", sel)
        pg.hover('[data-hprobe="1"]', timeout=2500) if False else None
        try:
            pg.hover(sel); pg.wait_for_timeout(380)
        except Exception as ex:
            print('  hover err', sel, str(ex)[:80]); continue
        after = pg.evaluate("""(sel)=>{ const e=document.querySelector(sel); const cs=getComputedStyle(e); const o={}; for (const p of ['backgroundColor','borderColor','color','boxShadow','transform','opacity','filter']) o[p]=cs[p]; return o; }""", sel)
        diff = [k[2:] for k in after if r.get('b_'+k) != after[k]]
        print('  %-10s %-26s cur=%-8s diff=%s %s' % (st, r['cls'], r['cur'], diff, ('tf=' + after['transform'][:24]) if 'transform' in diff else ''))
        pg.mouse.move(5, 700); pg.wait_for_timeout(120)
    ctx.close(); br.close()

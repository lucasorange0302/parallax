#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.231 조사 4 — lab 인라인 링크 스타일 · 주요 화면 390 스크린샷."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3231')

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    print(pg.evaluate("""() => { const a=[...document.querySelectorAll('#lab a')].find(a=>a.textContent.trim()==='원리'); if(!a) return 'none';
      const r=a.getBoundingClientRect(); const cs=getComputedStyle(a); const p=a.parentElement;
      const pcs=getComputedStyle(p);
      const cx=r.left+r.width/2, cy=r.top+r.height/2;
      const hits = [[-19,0],[19,0],[0,-19],[0,19],[0,0]].map(([dx,dy])=>{const e=document.elementFromPoint(cx+dx,cy+dy); return e ? (e.tagName+'.'+(e.className||'')) : null;});
      return JSON.stringify({rect:[r.x,r.y,r.width,r.height], disp:cs.display, pad:cs.padding, mar:cs.margin, fs:cs.fontSize, color:cs.color, lh:cs.lineHeight,
        before: getComputedStyle(a,'::before').content, after: getComputedStyle(a,'::after').content, afterW: getComputedStyle(a,'::after').width,
        p: {tag:p.tagName, cls:p.className, fs:pcs.fontSize, lh:pcs.lineHeight}, hits}); }"""))
    pg.evaluate("()=>{ const a=[...document.querySelectorAll('#lab a')].find(a=>a.textContent.trim()==='원리'); if(a) a.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / 'before_lablink_390.png'))
    ctx.close()

    # quick screenshots of key screens 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    for st in ['today', 'live', 'skymap', 'calendar', 'sites', 'manual', 'more']:
        if st == 'more':
            pg.evaluate("()=>{ const t=document.getElementById('tabMore'); if(t) t.click(); }")
            pg.wait_for_timeout(700)
            pg.screenshot(path=str(OUT / ('before_%s_390.png' % st)))
            continue
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(1100 if st in ('live','skymap','sites') else 800)
        if st == 'manual':
            pg.evaluate("()=>{ const el=document.querySelector('#manual .op-item'); if(el) el.scrollIntoView({block:'start'}); }")
            pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('before_%s_390.png' % st)))
    ctx.close()
    br.close()
print('done')

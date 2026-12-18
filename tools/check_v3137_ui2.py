#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3137-survey')
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for (w, h, path, mob, tag) in [(360, 800, 'mobile.html', True, 'p360'), (390, 844, 'mobile.html', True, 'p390'),
                                   (768, 1024, 'desktop.html', False, 't768'), (1280, 800, 'desktop.html', False, 'd1280')]:
        ctx, pg, errs = T.open_page(br, base, path, '#sites', viewport=(w, h), mobile=mob)
        pg.wait_for_timeout(6000)
        pg.evaluate("()=>{const f=document.getElementById('firstVisit'); if(f) f.hidden=true;"
                    "const c=document.getElementById('cookieFloat'); if(c) c.hidden=true;}")
        note = pg.evaluate("()=>({t: document.getElementById('siteWxNote').textContent, cls: document.getElementById('siteWxNote').className, h: Math.round(document.getElementById('siteWxNote').getBoundingClientRect().height)})")
        print(tag, 'note', json.dumps(note, ensure_ascii=False))
        # 넘침 검사
        m = pg.evaluate("""() => {
          const de = document.documentElement;
          const out = {ov: de.scrollWidth - de.clientWidth, clip: [], zero: []};
          document.querySelectorAll('#sites .site-card, #sites .site-wx-note, #sites .site-stats').forEach(el => {
            if (el.scrollWidth > el.clientWidth + 1) out.clip.push(el.className + ' ' + el.textContent.trim().slice(0,30));
          });
          return out;
        }""")
        print(tag, json.dumps(m, ensure_ascii=False))
        pg.evaluate("()=>{const n=document.getElementById('siteWxNote'); n.scrollIntoView({block:'center'});}")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / ('new-sites-top-%s.png' % tag)))
        if errs: print(tag, 'ERR', errs[:3])
        ctx.close()
    # 달력 D-Day 레일
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844))
    pg.wait_for_timeout(4000)
    pg.evaluate("()=>{const f=document.getElementById('firstVisit'); if(f) f.hidden=true; const c=document.getElementById('cookieFloat'); if(c)c.hidden=true;}")
    pg.evaluate("()=>{const r=document.getElementById('ddayRailCal'); r.scrollIntoView({block:'center'});}")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / 'new-cal-dday.png'))
    # 레드라이트
    pg.evaluate("()=>{document.body.classList.add('red');}")
    pg.wait_for_timeout(300)
    pg.evaluate("()=>{const r=document.getElementById('ddayRailCal'); r.scrollIntoView({block:'center'});}")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(OUT / 'new-cal-dday-red.png'))
    if errs: print('cal ERR', errs[:3])
    ctx.close(); br.close(); srv.shutdown()

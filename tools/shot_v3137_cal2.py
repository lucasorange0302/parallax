#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pathlib, sys, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3137-survey')
BASE = 'https://parallax-kr.vercel.app'

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         device_scale_factor=3, locale='ko-KR', timezone_id='Asia/Seoul',
                         user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
    pg = ctx.new_page()
    pg.goto(BASE + '/mobile.html#calendar', wait_until='networkidle')
    pg.wait_for_timeout(2000)
    pg.evaluate("()=>{const f=document.getElementById('firstVisit'); if(f) f.hidden=true;"
                "const c=document.getElementById('cookieFloat'); if(c) c.hidden=true;}")
    el = pg.query_selector('#skyCalGrid') or pg.query_selector('#skyCalPanel')
    el.scroll_into_view_if_needed()
    pg.wait_for_timeout(400)
    box = el.bounding_box()
    print(json.dumps(box))
    pg.screenshot(path=str(OUT / 'cal-zoom3.png'), clip={'x': box['x'], 'y': box['y'], 'width': min(box['width'], 390), 'height': min(box['height'], 260)})
    # 셀 하나의 구조와 상자
    info = pg.evaluate("""() => {
      const cells = [...document.querySelectorAll('#skyCalGrid .sc-cell, #skyCalGrid [data-day]')].slice(0,6);
      return cells.map(c => {
        const r = c.getBoundingClientRect();
        const kids = [...c.querySelectorAll('*')].filter(e => e.textContent.trim()).map(e => {
          const b = e.getBoundingClientRect();
          return {cls: e.className, tag: e.tagName, txt: e.textContent.trim().slice(0,14),
                  x: Math.round(b.x-r.x), y: Math.round(b.y-r.y), w: Math.round(b.width), h: Math.round(b.height),
                  fs: getComputedStyle(e).fontSize, pos: getComputedStyle(e).position};
        });
        return {cls: c.className, w: Math.round(r.width), h: Math.round(r.height), kids};
      });
    }""")
    print(json.dumps(info, ensure_ascii=False, indent=1)[:4000])
    ctx.close(); br.close()

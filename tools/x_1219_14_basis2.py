#!/usr/bin/env python3
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, 'https://parallax-kr.vercel.app', 'mobile.html', '#today', viewport=(360,800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}"); pg.wait_for_timeout(2800)
    print(pg.evaluate("() => { const b=document.getElementById('heroScoreBasis'); const r=b.getBoundingClientRect(); return JSON.stringify({txt:b.innerText, h:Math.round(r.height), kids:[...b.children].map(e=>[e.innerText, Math.round(e.getBoundingClientRect().width)]), bw:Math.round(b.getBoundingClientRect().width), cs:getComputedStyle(b).fontSize}); }"))
    ctx.close(); br.close()

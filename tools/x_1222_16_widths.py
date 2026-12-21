import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w in [1160,1180,1200,1220,1240,1260,1279,1280,1366]:
        ctx,pg,errs=T.open_page(br,'https://parallax-kr.vercel.app','desktop.html','#catalog',viewport=(w,800),mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(900)
        d=pg.evaluate("""()=>{const t=document.querySelector('.cat-tabs'); const r=t.getBoundingClientRect(); const sw=document.querySelector('.app-side'); return JSON.stringify({w:Math.round(r.width), sw:t.scrollWidth, cw:t.clientWidth, side: sw? Math.round(sw.getBoundingClientRect().width):0, sideShown: sw? getComputedStyle(sw).display!=='none':false});}""")
        print(w, d)
        ctx.close()
    br.close()

import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#live',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1800)
    r=pg.evaluate("""()=>{ const h=document.querySelector('#live .section-head h2'); const s=h.querySelector('.grad'); const hr=h.getBoundingClientRect(), sr=s.getBoundingClientRect(); const cs=getComputedStyle(h), ss=getComputedStyle(s);
      const range=document.createRange(); range.selectNodeContents(s); const rr=[...range.getClientRects()].map(x=>[Math.round(x.left),Math.round(x.top),Math.round(x.right),Math.round(x.bottom)]);
      return JSON.stringify({scrollY: window.scrollY, h:[Math.round(hr.left),Math.round(hr.top),Math.round(hr.right),Math.round(hr.bottom)], s:[Math.round(sr.left),Math.round(sr.top),Math.round(sr.right),Math.round(sr.bottom)], rr, ht:h.textContent, hcs:{ov:cs.overflow, disp:cs.display, w:cs.width, fs:cs.fontSize, lh:cs.lineHeight, tr:cs.transform, anim:cs.animation}, scs:{disp:ss.display, tr:ss.transform, pb:ss.paddingRight, ws:ss.whiteSpace}, head: (()=>{const sh=document.querySelector('#live .section-head'); const r=sh.getBoundingClientRect(); const c=getComputedStyle(sh); return {r:[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)], ovx:c.overflowX, ovy:c.overflowY, w:c.width};})()});}""")
    print(r)
    ctx.close(); br.close()

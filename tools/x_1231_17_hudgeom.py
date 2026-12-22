import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
JS = r"""() => {
  const box = e => { if (!e) return null; const r=e.getBoundingClientRect(); return [Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]; };
  const de = document.querySelector('#liveDeepChip'), ar = document.querySelector('#liveArtChip'), zo = document.querySelector('.live-zoom'),
        hu = document.querySelector('.live-hud-top'), st = document.querySelector('#liveStage'), lg = document.querySelector('.lguide-bar'), ca = document.querySelector('#liveCenterCard');
  return JSON.stringify({stage: box(st), hud: box(hu), deep: box(de), art: box(ar), zoom: box(zo), card: box(ca), lguide: box(lg),
    hudVar: st ? st.style.getPropertyValue('--live-hud-b') : null, short: st ? st.classList.contains('is-short') : null});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(768,1024,False),(1024,768,False),(1280,600,False),(1280,800,False),(360,800,True)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#live', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1900)
        if not mob:
            pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b && b.getAttribute('aria-expanded')==='false' && b.offsetParent) b.click(); }")
            pg.wait_for_timeout(400)
        print(w,h, pg.evaluate(JS))
        ctx.close()
    br.close()

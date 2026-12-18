import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
srv, base = T.local_server()
try:
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--no-sandbox'])
        for w,h,mob in [(390,844,True),(360,800,True)]:
            pg = b.new_page(viewport={'width':w,'height':h}, is_mobile=mob, has_touch=mob,
                            user_agent=T.UA if mob else None)
            pg.goto(f'{base}/mobile.html' if mob else f'{base}/desktop.html', wait_until='load')
            pg.wait_for_timeout(1200)
            pg.evaluate("()=>{location.hash='#live'}")
            pg.wait_for_timeout(2500)
            pg.evaluate("()=>{const t=document.getElementById('toast'); t.textContent='✨ 별자리 숨김 — 별·은하수·행성·달만 보입니다. (그림 설정은 기억합니다)'; t.classList.add('show')}")
            pg.wait_for_timeout(400)
            info = pg.evaluate("""()=>{
              const r=s=>{const e=document.querySelector(s); if(!e) return null; const b=e.getBoundingClientRect(); return {x:Math.round(b.x),y:Math.round(b.y),w:Math.round(b.width),h:Math.round(b.height),t:(e.textContent||'').trim().slice(0,60)}};
              return {vw:innerWidth,vh:innerHeight,
                toast:r('#toast'), card:r('#liveCenterCard'), quick:r('.live-quick'), zoom:r('.live-zoom'),
                stage:r('.live-stage'), tab:r('.tabbar')||r('nav.tabbar'),
                cardLH:getComputedStyle(document.querySelector('#liveCenterCard')).lineHeight,
                cardFS:getComputedStyle(document.querySelector('#liveCenterCard')).fontSize};
            }""")
            print(w,h,json.dumps(info,ensure_ascii=False))
            pg.screenshot(path=f'/workspace/screenshots/v3152/_probe_{w}_toast.png')
            pg.close()
        b.close()
finally:
    srv.shutdown()

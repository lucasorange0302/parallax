import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT=pathlib.Path('/workspace/screenshots/v3232'); OUT.mkdir(exist_ok=True)
srv, BASE = T.local_server()
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    # 390 live
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#live',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1700); pg.screenshot(path=str(OUT/'after_live_390.png'))
    # controls open
    pg.evaluate("()=>{ const p=document.querySelector('#live .live-panel'); if(p) p.classList.add('is-controls-open'); }")
    pg.wait_for_timeout(600); pg.screenshot(path=str(OUT/'after_live_ctrl_390.png'))
    ctx.close()
    # 1280 live
    ctx,pg,errs=T.open_page(br,BASE,'desktop.html','#live',viewport=(1280,800),mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1700); pg.screenshot(path=str(OUT/'after_live_1280.png'))
    ctx.close()
    # 390 guide bar forced
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#live',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ document.getElementById('liveGuide').hidden=false; }")
    pg.wait_for_timeout(400); pg.screenshot(path=str(OUT/'after_guide_390.png'))
    ctx.close()
    br.close()
print('ok')

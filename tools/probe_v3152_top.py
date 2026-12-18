import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390,844), mobile=True)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch(e){}")
        pg.wait_for_timeout(2500)
        print(json.dumps(pg.evaluate("""()=>{
          const out=[]; document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();
            if(r.width>40 && r.height>0 && r.top < 60 && r.bottom > 0 && getComputedStyle(e).visibility!=='hidden' && getComputedStyle(e).display!=='none'){
              out.push({tag:e.tagName,cls:(e.className||'').toString().slice(0,40),id:e.id,y:Math.round(r.top),h:Math.round(r.height),pos:getComputedStyle(e).position});}});
          return {scrollY:Math.round(scrollY), headh:getComputedStyle(document.documentElement).getPropertyValue('--headh'), items:out.slice(0,14)};}"""), ensure_ascii=False, indent=1))
        pg.screenshot(path='/workspace/screenshots/v3152/_probe_top.png', clip={'x':0,'y':0,'width':390,'height':140})
        ctx.close(); br.close()
finally:
    srv.shutdown()

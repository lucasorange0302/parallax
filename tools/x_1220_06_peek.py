import sys
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for path, vp, mob, st, name in [('desktop.html',(1280,800),False,'today','peek_1280_today'),('desktop.html',(1280,800),False,'plan','peek_1280_plan'),('mobile.html',(360,800),True,'today','peek_360_today')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#'+st, viewport=vp, mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1800)
        pg.screenshot(path='/workspace/tmp/v3207/%s.png' % name)
        ctx.close()
    br.close()
print('ok')

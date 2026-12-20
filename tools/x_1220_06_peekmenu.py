import sys
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for vp, mob, path, opener, name in [((390,844),True,'mobile.html','#tabMore','peek_menu_390'), ((1280,800),False,'desktop.html','#btnMore','peek_menu_1280'), ((360,800),True,'mobile.html','#tabMore','peek_menu_360')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=vp, mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1500)
        pg.click(opener); pg.wait_for_timeout(500)
        pg.screenshot(path='/workspace/tmp/v3207/%s.png' % name)
        ctx.close()
    br.close()
print('ok')

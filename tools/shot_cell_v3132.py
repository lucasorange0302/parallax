import sys
sys.path.insert(0,'tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, BASE = T.local_server()
with sync_playwright() as pw:
    br=pw.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#calendar',viewport=(390,844),mobile=True)
    ctx.close()
    ctx=br.new_context(viewport={'width':390,'height':844}, device_scale_factor=4, is_mobile=True, has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul')
    pg=ctx.new_page()
    pg.goto(BASE+'/mobile.html#calendar', wait_until='networkidle'); pg.wait_for_timeout(2500)
    pg.locator('#skcGrid').screenshot(path='/workspace/screenshots/v3132/cal-grid-zoom.png')
    ctx.close(); br.close()
srv.shutdown()

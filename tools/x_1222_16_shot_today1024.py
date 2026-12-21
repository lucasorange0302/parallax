import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,'https://parallax-kr.vercel.app','desktop.html','#today',viewport=(1024,768),mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.screenshot(path='/workspace/screenshots/v3222/before_today_1024.png')
    ctx.close(); br.close()
print('ok')

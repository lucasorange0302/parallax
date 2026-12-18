import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3152-before'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
srv, base = T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w,h,mob,tag) in [(390,844,True,'p390'),(1280,800,False,'d1280')]:
            page = 'mobile.html' if mob else 'desktop.html'
            ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w,h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch(e){}")
            for v in STATES:
                pg.evaluate("location.hash='#%s'" % v)
                pg.wait_for_timeout(700 if v not in ('skymap','sites','spacearchive') else 1700)
                pg.screenshot(path=str(OUT / f'{tag}_{v}.png'))
            ctx.close()
        br.close()
finally:
    srv.shutdown()
print('done')

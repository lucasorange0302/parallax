import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
OUT = pathlib.Path('/workspace/screenshots/v3196')
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv = None
    if MODE == 'before': base = 'https://parallax-kr.vercel.app'
    else: srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200 if MODE=='before' else 1500)
    el = pg.query_selector('#records .rec-card.is-open .rec-doubt')
    if el:
        el.scroll_into_view_if_needed(); pg.wait_for_timeout(250)
        el.screenshot(path=str(OUT / ('%s_records_doubt_390.png' % MODE)))
        print('shot', MODE, el.inner_text()[:60])
    else:
        print('missing', MODE)
    ctx.close(); br.close()
    if srv: srv.shutdown()

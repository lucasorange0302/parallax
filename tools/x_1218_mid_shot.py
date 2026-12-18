import pathlib, sys
sys.path.insert(0, str(pathlib.Path('tools').resolve()))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3181')
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, tag in [(768, 1024, False, 't768'), (1024, 768, False, 't1024')]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, base, page, '#learn', viewport=(w, h), mobile=mob)
        pg.wait_for_timeout(1000)
        pg.screenshot(path=str(OUT / ('%s_learn.png' % tag)))
        print(w, errs[:2])
        ctx.close()
    br.close()
srv.shutdown()

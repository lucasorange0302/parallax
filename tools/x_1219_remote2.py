import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3182_remote')
BASE = 'https://parallax-kr.vercel.app'
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    for (view, sel, name, pad) in [('#catalog', '#catalog .obj-card .aim-row', 'catalog390_aim', 60),
                                   ('#notices', '#notices .nt-card', 'notices390_card', 90),
                                   ('#news', '#news .news-card .nc-actions', 'news390_tr', 80),
                                   ('#records', '#records .rec-qa details', 'records390_qa', 90)]:
        pg.evaluate("v => { location.hash = v; }", view); pg.wait_for_timeout(1100)
        el = pg.locator(sel).first
        el.scroll_into_view_if_needed()
        pg.evaluate("(d) => window.scrollBy(0, -d)", pad)
        pg.wait_for_timeout(350)
        box = el.bounding_box()
        pg.screenshot(path=str(OUT / ('r_%s.png' % name)),
                      clip={'x': max(0, box['x']-12), 'y': max(0, box['y']-12), 'width': min(390, box['width']+24), 'height': box['height']+24})
    ctx.close(); br.close()
print('ok')

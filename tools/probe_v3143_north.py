import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
from test_v3143 import open_page
OUT = pathlib.Path('/workspace/screenshots/v3143')
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs, _ = open_page(br, base, '#live', art=True)
    pg.evaluate("() => OneulBam.setViewDate('2026-12-12','22:00')")
    pg.wait_for_timeout(400)
    for fov, name in ((68, 'p390_live_conart_north.png'), (46, 'p390_live_conart_north46.png')):
        pg.evaluate("(f) => LiveSky.setView(0, 50, f, 0)", fov)
        pg.wait_for_timeout(2000)
        pg.evaluate("() => { const t=document.getElementById('toast'); if(t) t.classList.remove('active'); }")
        pg.screenshot(path=str(OUT/name))
        print(name, [ (x['abbr'], x['ang'], x['fade']) for x in pg.evaluate("() => LiveSky.labelGuard().art")])
    br.close()
srv.shutdown()

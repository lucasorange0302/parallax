import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3182_remote'); OUT.mkdir(parents=True, exist_ok=True)
BASE = 'https://parallax-kr.vercel.app'
SHOTS = [('live390','mobile.html',390,True,'#live','#live .live-stage'),
 ('today390','mobile.html',390,True,'#today','#today .summary-card'),
 ('catalog390','mobile.html',390,True,'#catalog','#catalog .obj-card'),
 ('notices390','mobile.html',390,True,'#notices','#notices .nt-list'),
 ('records390','mobile.html',390,True,'#records','#records .rec-top'),
 ('news390','mobile.html',390,True,'#news','#news .news-card'),
 ('plan390','mobile.html',390,True,'#plan','#plan .lf-scale'),
 ('live1280','desktop.html',1280,False,'#live','#live .live-stage')]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    cache = {}
    for (name, page, w, mob, view, sel) in SHOTS:
        k = (page, w)
        if k not in cache:
            ctx, pg, errs = T.open_page(br, BASE, page, view, viewport=(w, 844 if mob else 800), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            cache[k] = (ctx, pg)
        ctx, pg = cache[k]
        pg.evaluate("v => { location.hash = v; }", view); pg.wait_for_timeout(1100)
        try:
            pg.locator(sel).first.screenshot(path=str(OUT / ('r_%s.png' % name)))
        except Exception as e:
            print('skip', name, str(e)[:50])
    for ctx, _ in cache.values(): ctx.close()
    br.close()
print('ok')

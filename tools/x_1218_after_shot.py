import pathlib, sys
sys.path.insert(0, str(pathlib.Path('tools').resolve()))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3181')
srv, base = T.local_server()
WANT = {390: ['learn', 'lab', 'glossary'], 1280: ['learn', 'lab', 'glossary']}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        for st in WANT[w]:
            pg.evaluate("location.hash='#%s'" % st)
            pg.wait_for_timeout(1000)
            pg.evaluate("window.scrollTo(0,0)")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / ('%s_%s.png' % ('m390' if mob else 'd1280', st))))
        print(w, 'errs', errs[:2])
        ctx.close()
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR',
                         timezone_id='Asia/Seoul', device_scale_factor=2, service_workers='block')
    pg = ctx.new_page()
    pg.goto(base + '/mobile.html#glossary', wait_until='load')
    pg.wait_for_timeout(2200)
    pg.evaluate("document.querySelector('#glossaryList').scrollIntoView()")
    pg.wait_for_timeout(500)
    el = pg.query_selector('#glossaryList')
    box = el.bounding_box()
    pg.screenshot(path=str(OUT / 'm390_gloss_rows.png'),
                  clip={'x': box['x'], 'y': box['y'], 'width': box['width'], 'height': min(300, box['height'])})
    ctx.close()
    br.close()
srv.shutdown()

import pathlib, sys
sys.path.insert(0, str(pathlib.Path('tools').resolve()))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3181_remote')
OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, tag in [(390, 844, True, 'm390'), (1280, 800, False, 'd1280')]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        for st in ('learn', 'lab', 'glossary'):
            pg.evaluate("location.hash='#%s'" % st)
            pg.wait_for_timeout(1100)
            pg.evaluate("window.scrollTo(0,0)")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / ('r_%s_%s.png' % (tag, st))))
        print(w, 'errs', errs[:2])
        ctx.close()
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR',
                         timezone_id='Asia/Seoul', device_scale_factor=2, service_workers='block')
    pg = ctx.new_page()
    pg.goto(BASE + '/mobile.html#glossary', wait_until='load')
    pg.wait_for_timeout(2600)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.evaluate("document.querySelector('#glossaryList').scrollIntoView({block:'center'})")
    pg.wait_for_timeout(600)
    el = pg.query_selector('#glossaryList')
    box = el.bounding_box()
    pg.screenshot(path=str(OUT / 'r_m390_gloss_rows.png'),
                  clip={'x': box['x'], 'y': max(0, box['y']), 'width': box['width'],
                        'height': min(300, box['height'])})
    ctx.close()
    br.close()

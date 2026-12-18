import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
from test_v3144 import open_page
OUT = pathlib.Path('/workspace/screenshots/v3144')
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs, _ = open_page(br, base, '#sites')
    pg.evaluate("() => document.getElementById('krMapPanel').scrollIntoView({block:'start'})")
    pg.evaluate("() => window.scrollBy(0, -60)")
    pg.wait_for_timeout(400)
    # 지도 제목 위로 쿠키를 옮긴 뒤 — 흐려진 상태
    pg.evaluate("""() => { const h = document.querySelector('#krMapPanel .krmap-head h2');
        const r = h.getBoundingClientRect();
        SpaceUI.moveCookieFloat(r.left + 30, r.top - 6); }""")
    pg.wait_for_timeout(1500)
    pg.screenshot(path=str(OUT / 'p390_cookie_over_map.png'))
    print('cookie', pg.evaluate("() => { const el=document.getElementById('cookieFloat'); return [el.className, getComputedStyle(el).opacity]; }"))
    # 지도 한가운데로
    pg.evaluate("""() => { const s = document.getElementById('krMap').getBoundingClientRect();
        SpaceUI.moveCookieFloat(s.left + s.width*0.62, s.top + s.height*0.45); }""")
    pg.wait_for_timeout(1500)
    pg.screenshot(path=str(OUT / 'p390_cookie_over_svg.png'))
    print('cookie2', pg.evaluate("() => { const el=document.getElementById('cookieFloat'); return [el.className, getComputedStyle(el).opacity]; }"))
    br.close()
srv.shutdown()

import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    txt = pg.evaluate("() => document.querySelector('#sites').innerText")
    import re
    for line in txt.split('\n'):
        if '계절별' in line or '18:30' in line: print('LINE', repr(line[:240]))
    print('has ~시', re.findall(r'\d{1,2}~\d{1,2}시', txt))
    print('over', pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"))
    # also the map card for that site if selectable
    # also check dashClock direct
    print('dashClock:', pg.evaluate("() => [window.pxDashClock('계절별 18:30~21:00 (3~5·10~11월 19~21시 / 6~9월 20~21시 / 12~2월 18:30~21시) · 월요일'), window.pxDashClock('1회 14:00 ~ 6회 21:00'), window.pxDashClock('18:10~01:30 · 화~일 14:00~22:00')]"))
    ctx.close(); br.close(); srv.shutdown()

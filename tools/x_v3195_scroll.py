import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("window.scrollTo(0, 3000)")
    pg.wait_for_timeout(300)
    print('before', pg.evaluate("window.scrollY"))
    pg.evaluate("() => { const b=[...document.querySelectorAll('.mobile-tab, nav a, .tabbar a, [data-view-link]')].find(e=>/도감/.test(e.innerText)); if(b) b.click(); }")
    pg.wait_for_timeout(900)
    print('after tab click', pg.evaluate("JSON.stringify({y: scrollY, hash: location.hash, screen: document.querySelector('section[data-view]:not([hidden])').getAttribute('data-view')})"))
    # use hash link
    pg.evaluate("location.hash = '#calendar'"); pg.wait_for_timeout(900)
    print('after hash', pg.evaluate("JSON.stringify({y: scrollY, screen: document.querySelector('section[data-view]:not([hidden])').getAttribute('data-view')})"))
    # scroll calendar and press date cell -> today
    pg.evaluate("location.hash = '#calendar'"); pg.wait_for_timeout(800)
    pg.evaluate("window.scrollTo(0, 1500)"); pg.wait_for_timeout(200)
    pg.evaluate("() => { const b=document.querySelector('#calGrid button, .cal-cell, .cal-day, [data-date]'); if (b) b.click(); }")
    pg.wait_for_timeout(900)
    print('after cal cell', pg.evaluate("JSON.stringify({y: scrollY, hash: location.hash, screen: (document.querySelector('section[data-view]:not([hidden])')||{}).getAttribute ? document.querySelector('section[data-view]:not([hidden])').getAttribute('data-view') : null})"))
    ctx.close(); br.close(); srv.shutdown()

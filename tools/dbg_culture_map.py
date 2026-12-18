import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page(); errs=[]
    pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(base+'/mobile.html#live', wait_until='load'); pg.wait_for_timeout(2500)
    print('init east?', pg.evaluate("() => Eastern.on"), pg.evaluate("() => LiveSky.map()"))
    pg.evaluate("() => document.getElementById('liveCultureBtn').click()")
    pg.wait_for_timeout(800)
    print('after on', pg.evaluate("() => Eastern.on"), pg.evaluate("() => LiveSky.map()"),
          pg.evaluate("() => document.querySelectorAll('#skyMap [data-sky^=\"con:\"]').length"))
    pg.evaluate("() => document.getElementById('liveCultureBtn').click()")
    pg.wait_for_timeout(800)
    print('after off', pg.evaluate("() => Eastern.on"), pg.evaluate("() => LiveSky.map()"),
          pg.evaluate("() => document.querySelectorAll('#skyMap [data-sky^=\"con:\"]').length"),
          pg.evaluate("() => document.querySelectorAll('#skyMap [data-sky^=\"eastcon:\"]').length"))
    pg.evaluate("() => { location.hash='#skymap'; }")
    pg.wait_for_timeout(2000)
    print('at map', pg.evaluate("() => Eastern.on"), pg.evaluate("() => LiveSky.map()"),
          pg.evaluate("() => document.querySelectorAll('#skyMap [data-sky^=\"con:\"]').length"),
          pg.evaluate("() => document.querySelectorAll('#skyMap [data-sky^=\"eastcon:\"]').length"))
    print('errs', errs)
    br.close()
srv.shutdown()

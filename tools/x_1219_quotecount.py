import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
for base in ['https://parallax-kr.vercel.app', '']:
    srv=None
    if not base: srv, base = T.local_server()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390,844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        op=cl=dq=0
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(520)
            t = pg.evaluate("() => [...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden).map(x=>x.innerText).join('\\n')")
            if st in ('notices','spacearchive'): continue
            op += t.count('「'); cl += t.count('」'); dq += t.count('"')
        print('LIVE' if base.startswith('http') and 'vercel' in base else 'LOCAL', 'open', op, 'close', cl, 'dq', dq)
        ctx.close(); br.close()
        if srv: srv.shutdown()

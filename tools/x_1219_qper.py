import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    tot=0; dq=0
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(520)
        t = pg.evaluate("() => [...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden).map(x=>x.innerText).join('\\n')")
        if st in ('notices','spacearchive'): continue
        c=t.count('「'); q=t.count('"'); tot+=c; dq+=q
        if c or q: print('after', st, c, q)
    print('after total 「', tot, 'dq', dq)
    ctx.close(); br.close(); srv.shutdown()

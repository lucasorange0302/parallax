#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
out = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(700)
        txt = pg.evaluate("() => { const v=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden); return v.map(x=>x.innerText).join('\\n'); }")
        out[st] = txt
    ctx.close(); br.close(); srv.shutdown()
pathlib.Path('/workspace/tmp/v3195_text390_after.json').write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
print('wrote', sum(len(v) for v in out.values()))

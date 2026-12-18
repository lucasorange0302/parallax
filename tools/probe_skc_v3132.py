import sys, time
sys.path.insert(0,'tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, BASE = T.local_server()
with sync_playwright() as pw:
    br=pw.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#calendar',viewport=(390,844),mobile=True)
    t0=time.time(); d=pg.evaluate("() => window.OneulBam.skyCal('2026-12')")
    print('render ms', round((time.time()-t0)*1000)); print('note', d['note'])
    for x in d['days']:
        print(x['date'], x['status'], 'up',x['moonUp'], 'dark',x['dark'], 'ev',x['ev'])
    print('errs', errs[:3])
    ctx.close(); br.close(); srv.shutdown()

import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from check_v3137_basis import READ
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844))
    pg.wait_for_timeout(5000)
    pg.evaluate("()=>{const f=document.getElementById('firstVisit'); if(f) f.hidden=true;const c=document.getElementById('cookieFloat'); if(c) c.hidden=true;}")
    for d, t in [('2026-12-14', None), ('2026-12-14', '22:00'), ('2026-12-15', None), ('2026-12-13', '00:35')]:
        pg.evaluate("([d,t]) => OneulBam.setViewDate(d, t)", [d, t])
        pg.wait_for_timeout(1100)
        r = pg.evaluate(READ)
        dd = pg.evaluate("d => { const sc = OneulBam.nightScore(d); return {score: sc.score, cloud: sc.cloud}; }", d)
        print(d, t, '| hero', r['score'], '| nightScore', dd['score'], '| basis', r['basis'], '|', r['cloudSide'])
    ctx.close(); br.close(); srv.shutdown()

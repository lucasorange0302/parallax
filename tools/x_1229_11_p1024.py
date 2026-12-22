import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h in [(1040,800),(1080,800),(1100,800),(1120,800),(1140,800),(1160,800)]:
        ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#plan', viewport=(w,h), mobile=False)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1200)
        r = pg.evaluate("""() => { const s=[...document.querySelectorAll('.log-form .lf-scale')]; return s.map(x=>{const r=x.getBoundingClientRect(); const t=[...x.querySelectorAll('.lf-tick')].map(b=>{const q=b.getBoundingClientRect(); return [Math.round(q.left*10)/10, Math.round(q.right*10)/10]}); return {l:Math.round(r.left*10)/10, r:Math.round(r.right*10)/10, w:Math.round(r.width*10)/10, t};}); }""")
        print(w, json.dumps(r))
        ctx.close()
    br.close()
SRV.shutdown()

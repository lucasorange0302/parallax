import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
JS = open('tools/x_1219_orphan_widths.py').read().split('"""')[1]
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#calendar', viewport=(1024,768), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    rows = json.loads(pg.evaluate(JS))
    for r in rows:
        if len(r['lines'][-1].replace(' ','')) <= 3: print(r)
    # print all event titles lines
    for r in rows:
        if 'STRONG' in str(r['cls']) or r['cls'] == '': print(r['cls'], r['lines'])
    ctx.close(); br.close(); srv.shutdown()

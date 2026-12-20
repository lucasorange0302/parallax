import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
JS = open('tools/x_1219_orphan_widths.py').read().split('"""')[1]
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, 'https://parallax-kr.vercel.app', 'desktop.html', '#calendar', viewport=(1024,768), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    rows = json.loads(pg.evaluate(JS))
    for r in rows: print(len(r['lines']), r['lines'])
    ctx.close(); br.close()

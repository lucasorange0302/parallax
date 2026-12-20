import json, re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#science', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("() => { document.querySelectorAll('#science details.principle').forEach(d => d.open = true); }")
    pg.wait_for_timeout(600)
    txt = pg.evaluate("() => document.getElementById('science').innerText")
    hy = re.findall(r'(?<![\w\d])-\d+(?:\.\d+)?', txt)
    mi = re.findall(r'−\d+(?:\.\d+)?', txt)
    print('science expanded: hyphen-neg', hy[:20], '| minus', mi[:20], '| len', len(txt))
    ctx.close(); br.close(); srv.shutdown()

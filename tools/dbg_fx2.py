import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v3153 as V
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = V.T.local_server()
    ctx, pg, errs = V.open_fx(br, base, path='desktop.html', viewport=(1280, 800), mobile=False, wait=6000)
    cards = json.loads(pg.evaluate(V.CARDS))
    print('n', len(cards))
    from collections import Counter
    print(Counter(c['site'] for c in cards))
    print('seq', [c['meta'][-20:] for c in cards[:8]])
    print('errs', errs[:3])
    br.close(); srv.shutdown()

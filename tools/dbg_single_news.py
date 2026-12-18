import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v3153 as V
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = V.T.local_server()
    ctx, pg, errs = V.open_fx(br, base, path='패럴랙스지도.html', wait=5000)
    cards = json.loads(pg.evaluate(V.CARDS))
    print('n', len(cards), 'first', cards[0]['sum'][:60] if cards else '')
    print('junk', sum(1 for c in cards if 'Archive Submissions' in c['sum'] or 'appeared first on' in c['sum']))
    print('errs', errs[:2])
    br.close(); srv.shutdown()

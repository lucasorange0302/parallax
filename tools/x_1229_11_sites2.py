import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright
URLS = ['https://www.ganghwa.go.kr/manisan/', 'http://www.hc.go.kr/hwangmaesan.web']
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(locale='ko-KR', ignore_https_errors=True)
    pg = ctx.new_page()
    for u in URLS:
        try:
            r = pg.goto(u, wait_until='domcontentloaded', timeout=25000)
            pg.wait_for_timeout(1200)
            print(json.dumps({'url': u, 'status': r.status if r else None, 'final': pg.url, 'title': pg.title()[:60]}, ensure_ascii=False))
        except Exception as e:
            print(json.dumps({'url': u, 'error': str(e)[:160]}, ensure_ascii=False))
    ctx.close(); br.close()

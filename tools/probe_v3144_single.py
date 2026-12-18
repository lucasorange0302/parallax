import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else ''
srv, base = (None, BASE) if BASE else T.local_server()
URL = base + '/' + ('%ED%8C%A8%EB%9F%B4%EB%9E%99%EC%8A%A4%EC%A7%80%EB%8F%84.html' if BASE else '패럴랙스지도.html')
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR',
                         timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror ' + str(e)[:200]))
    pg.on('console', lambda m: errs.append('console ' + m.text[:200]) if m.type == 'error' else None)
    # 단일 파일판은 바깥 요청이 없어야 합니다 — 예보도 못 받는 상태로 둡니다
    pg.route('https://api.open-meteo.com/**', lambda r, q: r.abort())
    pg.goto(URL + '#sites', wait_until='load'); pg.wait_for_timeout(2600)
    pg.evaluate("() => { const f=document.getElementById('firstVisit'); if (f) f.hidden=true; }")
    print('url', pg.url)
    print('ver', pg.evaluate("() => (document.querySelector('[data-app-version]')||{}).textContent"))
    print('map', json.dumps(pg.evaluate("() => ({ nights: !!document.getElementById('krMapNights'), top: !!document.getElementById('krMapTop'), state: window.KrMap ? KrMap.state().scored : null })"), ensure_ascii=False))
    pg.evaluate("() => document.querySelector('#krMapNights [data-kr-night=\"1\"]').click()")
    pg.wait_for_timeout(1400)
    print('night1', json.dumps(pg.evaluate("() => ({ n: KrMap.state().night, d: KrMap.state().nightDate, scored: KrMap.state().scored, note: document.getElementById('krMapNote').textContent })"), ensure_ascii=False))
    print('errs', errs[:4])
    br.close()
if srv: srv.shutdown()

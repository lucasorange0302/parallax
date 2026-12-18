import sys, pathlib, json, datetime as dt, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
exec(open('tools/probe_v3144_head.py').read().split('srv, base')[0].split('from playwright.sync_api import sync_playwright')[1])
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True, locale='ko-KR',
                         timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page(); pg.route('https://api.open-meteo.com/**', mock)
    pg.goto(base + '/mobile.html#sites', wait_until='load'); pg.wait_for_timeout(2800)
    def place(x, y): pg.evaluate("([x,y]) => SpaceUI.moveCookieFloat(x,y)", [x, y])
    def read(): return pg.evaluate("() => { const el=document.getElementById('cookieFloat'); return [el.className, getComputedStyle(el).opacity, SpaceUI.cookieFloat().texts]; }")
    place(6, 430); pg.wait_for_timeout(1200); print('margin(left 6,430)', read(),
        pg.evaluate("([x,y]) => { const e = document.elementFromPoint(x+20, y+20); return e ? (e.id || e.className || e.tagName) : null; }", [6, 430]))
    place(330, 700); pg.wait_for_timeout(1200); print('margin(right 330,700)', read())
    # 지도 위
    r = pg.evaluate("() => { const b=document.querySelector('.krmap-frame').getBoundingClientRect(); return [b.left+b.width/2-20, b.top+b.height/2-20]; }")
    place(r[0], r[1]); pg.wait_for_timeout(1200); print('map center', read())
    # 카드 안 일반 글자(제목 아님) — krc-row 아닌 곳: 지도 아래 목록 버튼
    r2 = pg.evaluate("() => { const b=document.querySelector('#krMapList .krl-item').getBoundingClientRect(); return [b.left+10, b.top+5]; }")
    place(r2[0], r2[1]); pg.wait_for_timeout(1200); print('list item(button)', read(), 'at', r2,
        pg.evaluate("([x,y]) => { const e = document.elementFromPoint(x+20, y+20); return e ? (e.id || e.className || e.tagName) : null; }", [r2[0], r2[1]]))
    # 떠다니는 쿠키가 스스로 움직이는지 (정지 아님)
    a = pg.evaluate("() => [SpaceUI.cookieFloat().x, SpaceUI.cookieFloat().y]"); pg.wait_for_timeout(1500)
    b = pg.evaluate("() => [SpaceUI.cookieFloat().x, SpaceUI.cookieFloat().y]")
    print('moves', a, b, a != b)
    br.close()
srv.shutdown()

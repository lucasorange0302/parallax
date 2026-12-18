import sys, pathlib, json, datetime as dt, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
exec(open('tools/probe_v3144_head.py').read().split('srv, base')[0].split('from playwright.sync_api import sync_playwright')[1])

PLACE = """(sel) => {
  const t = document.querySelector(sel);
  if (!t) return { miss: sel };
  const r = t.getBoundingClientRect();
  SpaceUI.moveCookieFloat(r.left + Math.min(r.width / 2, 200) - 20, r.top + Math.min(r.height / 2, 40));
  return true;
}"""
READ = """() => {
  const c = SpaceUI.cookieFloat();
  const el = document.getElementById('cookieFloat');
  return { cls: el.className, op: getComputedStyle(el).opacity, disp: getComputedStyle(el).display, rect: c.rect };
}"""

srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True, locale='ko-KR',
                         timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page(); pg.route('https://api.open-meteo.com/**', mock)
    pg.goto(base + '/mobile.html#sites', wait_until='load'); pg.wait_for_timeout(3000)
    pg.evaluate("() => { const f=document.getElementById('firstVisit'); if(f) f.hidden=true; }")
    for sel in ['#krMapPanel .krmap-head h2', '#krMapPanel .krmap-head', '#krMap', '#krMapCard', '#sites .section-head h2', '#siteGrid .site-card']:
        pg.evaluate(PLACE, sel)
        pg.wait_for_timeout(1150)
        print('%-34s' % sel, json.dumps(pg.evaluate(READ), ensure_ascii=False))
    # 라이브 화면 — 숨김인가
    pg.evaluate("() => window.__views.go('live')"); pg.wait_for_timeout(1400)
    print('live', json.dumps(pg.evaluate(READ), ensure_ascii=False))
    print('live visible?', pg.evaluate("() => !!document.getElementById('cookieFloat') && getComputedStyle(document.getElementById('cookieFloat')).display !== 'none'"))
    # 다른 화면으로 돌아오면 다시 뜨는가
    pg.evaluate("() => window.__views.go('today')"); pg.wait_for_timeout(1200)
    print('today', json.dumps(pg.evaluate(READ), ensure_ascii=False))
    # ☰ 더보기 → 오늘의 우주 쿠키 로 여전히 열리는가
    pg.evaluate("() => window.__views.go('live')"); pg.wait_for_timeout(1000)
    pg.evaluate("() => { const b=document.querySelector('#moreMenu [data-open=\"cookie\"]') || document.querySelector('[data-open=\"cookie\"]'); if (b) b.click(); }")
    pg.wait_for_timeout(900)
    print('drawer open', pg.evaluate("() => { const d=document.getElementById('cookieDrawer'); return d ? !d.hidden : null; }"))
    br.close()
srv.shutdown()

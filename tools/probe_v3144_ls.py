import sys, pathlib, json, datetime as dt, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
exec(open('tools/probe_v3144_urls.py').read().split('srv, base')[0].split('from playwright.sync_api import sync_playwright')[1])

srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True, locale='ko-KR',
                         timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page(); pg.route('https://api.open-meteo.com/**', mock)
    pg.goto(base + '/mobile.html#sites', wait_until='load'); pg.wait_for_timeout(3200)
    pg.evaluate("() => { const f=document.getElementById('firstVisit'); if(f) f.hidden=true; }")
    print('keys 12-13', pg.evaluate("() => Object.keys(localStorage).filter(k=>k.indexOf('skywx.')===0 && k.indexOf('2026-12-13')>0).slice(0,6)"))
    print('mem 13', pg.evaluate("() => { const s = SkyWeather.cached(37.5665,126.978,'2026-12-13'); return s ? {date:s.date, first:s.series[0], n:s.series.length} : null; }"))
    print('mem 12', pg.evaluate("() => { const s = SkyWeather.cached(37.5665,126.978,'2026-12-12'); return s ? {date:s.date, first:s.series[0], n:s.series.length} : null; }"))
    br.close()
srv.shutdown()

import sys, pathlib, json
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    # ① #today 390 넘침
    for hash_, path in (('#today','mobile.html'), ('#sites','패럴랙스지도.html')):
        ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True,
                             locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
        ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
        pg = ctx.new_page(); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.on('console', lambda m: errs.append(m.text[:160]) if m.type=='error' and 'Failed to load' not in m.text else None)
        pg.route('https://api.open-meteo.com/**', lambda r,q: r.fulfill(status=200, content_type='application/json',
            body=json.dumps({'timezone':'Asia/Seoul','hourly':{'time':['2026-12-12T%02d:00'%h for h in range(24)],'cloud_cover':[10]*24,'precipitation_probability':[0]*24,'precipitation':[0]*24}})))
        pg.goto(base+'/'+path+hash_, wait_until='load'); pg.wait_for_timeout(3200)
        pg.evaluate("() => { const b=document.querySelector('#firstVisit [data-fv=\"keep\"]'); if(b)b.click(); const f=document.getElementById('firstVisit'); if(f)f.hidden=true; }")
        over = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        st = pg.evaluate("() => window.KrMap ? KrMap.state() : null")
        print(path, hash_, 'overflow', over, 'map', None if not st else (st['provinces'], st['markers'], st['scored']), 'errs', errs[:2])
        if hash_ == '#sites':
            pg.evaluate("() => KrMap.select('r:39')")
            pg.wait_for_timeout(500)
            pg.screenshot(path='/workspace/screenshots/v3143/single_p390_region_map.png')
        ctx.close()
    br.close()
srv.shutdown()

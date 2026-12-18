#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.143 빠른 확인 — 지도 뼈대·점수·카드·라벨 금지 띠·별자리 그림."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlibrary = pathlib.Path('/workspace/screenshots/v3143probe')
OUT.mkdir(parents=True, exist_ok=True)

LAT = pathlib.Path(__file__).resolve().parent.parent
UA = T.UA

import json as _json
import urllib.parse as _up


def mock_weather(route, req):
    u = _up.urlparse(req.url)
    q = _up.parse_qs(u.query)
    lats = (q.get('latitude', ['0'])[0] or '0').split(',')
    lons = (q.get('longitude', ['0'])[0] or '0').split(',')
    start = q.get('start_date', ['2026-12-12'])[0]
    import datetime as _dt
    d0 = _dt.date.fromisoformat(start)
    rows = []
    for i in range(len(lats)):
        times, cc, pp, pm = [], [], [], []
        for d in range(2):
            day = (d0 + _dt.timedelta(days=d)).isoformat()
            for h in range(24):
                times.append('%sT%02d:00' % (day, h))
                cc.append(18); pp.append(3); pm.append(0)
        rows.append({'latitude': float(lats[i]), 'longitude': float(lons[i]), 'timezone': 'Asia/Seoul',
                     'hourly': {'time': times, 'cloud_cover': cc,
                                'precipitation_probability': pp, 'precipitation': pm}})
    body = rows[0] if len(rows) == 1 else rows
    route.fulfill(status=200, content_type='application/json', body=_json.dumps(body))



def run():
    srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                                 locale='ko-KR', timezone_id='Asia/Seoul', user_agent=UA,
                                 service_workers='block')
            ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');localStorage.setItem('bw.deepExt','0');}catch(e){}")
            pg = ctx.new_page()
            errs = []
            pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
            pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' else None)
            pg.route('https://api.open-meteo.com/**', mock_weather)
            pg.goto(base + '/mobile.html#sites', wait_until='load')
            pg.wait_for_timeout(2500)
            pg.evaluate("""() => { const b=document.querySelector('#firstVisit [data-fv="keep"]'); if(b) b.click();
              const f=document.getElementById('firstVisit'); if(f) f.hidden=true; }""")
            print('view', pg.evaluate("window.__views.current()"))
            st = pg.evaluate("() => KrMap.state()")
            print('state', json.dumps({k: st[k] for k in ['date','layer','loading','failed','scored','siteScored','provinces','markers','siteMarkers','box']}, ensure_ascii=False))
            print('regions', json.dumps(st['regionScores'][:4], ensure_ascii=False))
            pg.wait_for_timeout(800)
            pg.evaluate("() => { const p=document.getElementById('krMapPanel'); p.scrollIntoView({block:'start'}); }")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / 'p390_map_region.png'))
            pg.evaluate("() => KrMap.select('r:31')")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / 'p390_map_card.png'))
            print('card', pg.evaluate("() => document.getElementById('krMapCard').textContent.slice(0,200)"))
            pg.evaluate("() => KrMap.setLayer('site')")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / 'p390_map_site.png'))
            pg.evaluate("() => document.body.classList.add('red')")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / 'p390_map_red.png'))
            pg.evaluate("() => document.body.classList.remove('red')")
            over = pg.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
            print('overflow', over)
            print('errors', errs[:5])
            br.close()
    finally:
        srv.shutdown()


run()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.147 밤의 띠·달 위상 그림 — 화면에서 바로 확인(개발용)."""
import datetime as dt, json, pathlib, sys, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

srv, base = T.local_server()
OUT = pathlib.Path('/workspace/screenshots/v3147'); OUT.mkdir(parents=True, exist_ok=True)


def mock(route, req):
    u = urllib.parse.urlparse(req.url); q = urllib.parse.parse_qs(u.query)
    lats = (q.get('latitude', ['0'])[0] or '0').split(',')
    start = q.get('start_date', ['2026-12-12'])[0]
    d0 = dt.date.fromisoformat(start); rows = []
    for i in range(len(lats)):
        times, cc, pp, pm = [], [], [], []
        for d in range(2):
            day = (d0 + dt.timedelta(days=d)).isoformat()
            for h in range(24):
                times.append('%sT%02d:00' % (day, h)); cc.append(12); pp.append(2); pm.append(0)
        rows.append({'latitude': float(lats[i]), 'longitude': 0, 'timezone': 'Asia/Seoul',
                     'hourly': {'time': times, 'cloud_cover': cc,
                                'precipitation_probability': pp, 'precipitation': pm}})
    route.fulfill(status=200, content_type='application/json', body=json.dumps(rows[0] if len(rows) == 1 else rows))

try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                             locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA,
                             service_workers='block', device_scale_factor=2)
        ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');localStorage.setItem('bw.deepExt','0');}catch(e){}")
        pg = ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
        pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' else None)
        pg.route('https://api.open-meteo.com/**', mock)
        pg.goto(base + '/mobile.html#today', wait_until='load'); pg.wait_for_timeout(3200)
        pg.evaluate("() => { const f=document.getElementById('firstVisit'); if (f) f.hidden=true; const s=document.getElementById('bwSplash'); if(s)s.remove(); }")
        pg.evaluate("() => OneulBam.setViewDate('2026-12-12','22:00')")
        pg.wait_for_timeout(600)
        d = pg.evaluate("() => { const d = OneulBam.nightCardData(); return JSON.parse(JSON.stringify({region:d.region, kind:d.placeKind, band:{from:d.band.from,to:d.band.to,levels:d.band.levels.join(''),moon:d.band.moon.join(''),darkFrac:d.band.darkFrac,moonFrac:d.band.moonFrac,hours:d.band.hours,darkStartAbs:d.band.darkStartAbs,darkEndAbs:d.band.darkEndAbs}, mark:d.mark, best:d.best, moon:d.moon})); }")
        print(json.dumps(d, ensure_ascii=False)[:1600])
        pg.evaluate("() => NightCard.open()")
        pg.wait_for_timeout(500)
        info = pg.evaluate("""() => { const l = NightCard.last();
            const ev = document.getElementById('nightCardCanvas');
            return { open: NightCard.isOpen(), lines: l.lines, metrics: l.metrics, legend: l.legend,
                     band: {x0: l.band.x0, x1: l.band.x1, yTop: l.band.yTop, yBot: l.band.yBot, hours: l.band.hours, labels: l.band.labels, mark: l.band.mark},
                     sub: (document.getElementById('ncSub')||{}).textContent }; }""")
        print('lines', info['lines'])
        print('metrics', info['metrics'])
        print('legend', info['legend'])
        print('sub', info['sub'])
        print('band', json.dumps(info['band'], ensure_ascii=False)[:700])
        # canvas PNG (1080×1350 그대로)
        import base64
        def dump(name):
            url = pg.evaluate("() => NightCard.last().canvas.toDataURL('image/png')")
            (OUT / name).write_bytes(base64.b64decode(url.split(',', 1)[1]))
        dump('card_today_2200.png')
        pg.screenshot(path=str(OUT / 'p390_card_modal.png'))
        # red mode
        pg.evaluate("() => { NightCard.close(); document.getElementById('btnRed').click(); }")
        pg.wait_for_timeout(500)
        pg.evaluate("() => NightCard.open()"); pg.wait_for_timeout(600)
        dump('card_today_red.png')
        pg.screenshot(path=str(OUT / 'p390_card_red.png'))
        print('errors', errs[:6])
        br.close()
finally:
    srv.shutdown()

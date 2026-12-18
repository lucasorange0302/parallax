import sys, pathlib, json, datetime as dt, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

def mock(route, req):
    u = urllib.parse.urlparse(req.url); q = urllib.parse.parse_qs(u.query)
    lats = (q.get('latitude', ['0'])[0] or '0').split(',')
    start = q.get('start_date', ['2026-12-12'])[0]
    d0 = dt.date.fromisoformat(start)
    rows = []
    for i in range(len(lats)):
        times, cc = [], []
        for d in range(2):
            day = (d0 + dt.timedelta(days=d)).isoformat()
            for h in range(24):
                times.append('%sT%02d:00' % (day, h)); cc.append(10 if d == 0 else 90)
        rows.append({'latitude': float(lats[i]), 'longitude': 0, 'timezone': 'Asia/Seoul',
                     'hourly': {'time': times, 'cloud_cover': cc,
                                'precipitation_probability': [1]*len(times), 'precipitation': [0]*len(times)}})
    route.fulfill(status=200, content_type='application/json', body=json.dumps(rows[0] if len(rows)==1 else rows))

srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True, locale='ko-KR',
                         timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page()
    urls = []
    pg.on('request', lambda r: urls.append(r.url) if 'open-meteo' in r.url else None)
    pg.route('https://api.open-meteo.com/**', mock)
    pg.goto(base + '/mobile.html#sites', wait_until='load'); pg.wait_for_timeout(3000)
    pg.evaluate("() => { const f=document.getElementById('firstVisit'); if(f) f.hidden=true; }")
    print('after load', len(urls))
    for u in urls:
        q = urllib.parse.parse_qs(urllib.parse.urlparse(u).query)
        print('  start', q.get('start_date'), 'end', q.get('end_date'), 'nlat', len((q.get('latitude',[''])[0] or '').split(',')))
    urls.clear()
    pg.evaluate("() => document.querySelector('#krMapNights [data-kr-night=\"1\"]').click()")
    pg.wait_for_timeout(3000)
    print('after night1', len(urls))
    for u in urls:
        q = urllib.parse.parse_qs(urllib.parse.urlparse(u).query)
        print('  start', q.get('start_date'), 'end', q.get('end_date'), 'nlat', len((q.get('latitude',[''])[0] or '').split(',')))
    br.close()
srv.shutdown()

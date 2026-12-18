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
                times.append('%sT%02d:00' % (day, h)); cc.append(12 if d == 0 else 95)
        rows.append({'latitude': float(lats[i]), 'longitude': 0, 'timezone': 'Asia/Seoul',
                     'hourly': {'time': times, 'cloud_cover': cc,
                                'precipitation_probability': [2]*len(times), 'precipitation': [0]*len(times)}})
    route.fulfill(status=200, content_type='application/json', body=json.dumps(rows[0] if len(rows)==1 else rows))

srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob, name) in [(390, 844, True, 'p390'), (360, 800, True, 'p360'), (1280, 800, False, 'd1280')]:
        ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=mob, has_touch=mob, locale='ko-KR',
                             timezone_id='Asia/Seoul', user_agent=T.UA if mob else None, service_workers='block')
        ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
        pg = ctx.new_page(); pg.route('https://api.open-meteo.com/**', mock)
        pg.goto(base + '/' + ('mobile.html' if mob else 'desktop.html') + '#sites', wait_until='load')
        pg.wait_for_timeout(3000)
        pg.evaluate("() => { const f=document.getElementById('firstVisit'); if(f) f.hidden=true; const t=document.getElementById('toast'); if(t) t.classList.remove('active'); }")
        pg.evaluate("() => document.getElementById('krMapPanel').scrollIntoView({block:'start'})")
        pg.evaluate("() => window.scrollBy(0, -70)")
        pg.wait_for_timeout(400)
        pg.screenshot(path='/workspace/screenshots/v3144probe/%s_head.png' % name)
        print(name, 'over', pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth)"),
              'head', pg.evaluate("""() => { const h=document.querySelector('.krmap-head'); const r=h.getBoundingClientRect();
                const n=document.getElementById('krMapNights').getBoundingClientRect();
                const t=document.getElementById('krMapNote').getBoundingClientRect();
                return {head:[Math.round(r.width),Math.round(r.height)], nights:[Math.round(n.left),Math.round(n.top),Math.round(n.width),Math.round(n.height)],
                        note:[Math.round(t.left),Math.round(t.top),Math.round(t.width)], overlap: (n.bottom>t.top && t.right>n.left && t.bottom>n.top && n.right>t.left)}; }"""))
        ctx.close()
    br.close()
srv.shutdown()

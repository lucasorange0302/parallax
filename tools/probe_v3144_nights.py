import sys, pathlib, json, datetime as dt, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright


def mock(route, req):
    """오늘 밤 구름 18% · 내일 밤 구름 88% — 밤을 바꾸면 점수가 달라져야 합니다."""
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
                times.append('%sT%02d:00' % (day, h)); cc.append(18 if d == 0 else 88)
        rows.append({'latitude': float(lats[i]), 'longitude': 0, 'timezone': 'Asia/Seoul',
                     'hourly': {'time': times, 'cloud_cover': cc,
                                'precipitation_probability': [3] * len(times), 'precipitation': [0] * len(times)}})
    route.fulfill(status=200, content_type='application/json', body=json.dumps(rows[0] if len(rows) == 1 else rows))

srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR',
                         timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch(e){}")
    pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror ' + str(e)[:200]))
    pg.on('console', lambda m: errs.append('console ' + m.text[:200]) if m.type == 'error' else None)
    pg.route('https://api.open-meteo.com/**', mock)
    pg.goto(base + '/mobile.html#sites', wait_until='load')
    pg.wait_for_timeout(3200)
    pg.evaluate("() => { const b=document.querySelector('#firstVisit [data-fv=\"keep\"]'); if(b) b.click(); const f=document.getElementById('firstVisit'); if(f) f.hidden=true; const t=document.getElementById('toast'); if(t) t.classList.remove('active'); }")
    st = pg.evaluate("() => KrMap.state()")
    print('state0', json.dumps({k: st[k] for k in ('date','night','nightDate','nightLabel','scored','top')}, ensure_ascii=False))
    print('note', pg.evaluate("() => document.getElementById('krMapNote').textContent"))
    print('topchips', pg.evaluate("() => [...document.querySelectorAll('#krMapTop [data-krtop]')].map(b=>b.textContent)"))
    print('nights', pg.evaluate("() => [...document.querySelectorAll('#krMapNights [data-kr-night]')].map(b=>[b.textContent,b.getAttribute('aria-pressed')])"))
    print('seoul', pg.evaluate("() => document.querySelector('#krMap [data-kr=\"r:11\"] .kr-num').textContent"))
    pg.evaluate("() => document.getElementById('krMapTop').scrollIntoView()")
    pg.wait_for_timeout(200)
    pg.screenshot(path='/workspace/screenshots/v3144probe/p390_map_top.png')
    # 내일 밤
    pg.evaluate("() => document.querySelector('#krMapNights [data-kr-night=\"1\"]').click()")
    pg.wait_for_timeout(2500)
    st = pg.evaluate("() => KrMap.state()")
    print('state1', json.dumps({k: st[k] for k in ('date','night','nightDate','nightLabel','scored','top')}, ensure_ascii=False))
    print('note1', pg.evaluate("() => document.getElementById('krMapNote').textContent"))
    print('seoul1', pg.evaluate("() => document.querySelector('#krMap [data-kr=\"r:11\"] .kr-num').textContent"))
    print('appdate', pg.evaluate("() => OneulBam.state.dateStr"))
    pg.screenshot(path='/workspace/screenshots/v3144probe/p390_map_tomorrow.png')
    # 다시 오늘 밤 — 캐시 사용(요청 0)
    pg.evaluate("() => document.querySelector('#krMapNights [data-kr-night=\"0\"]').click()")
    pg.wait_for_timeout(900)
    print('back', pg.evaluate("() => KrMap.state().nightDate"), pg.evaluate("() => document.querySelector('#krMap [data-kr=\"r:11\"] .kr-num').textContent"))
    over = pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth)")
    print('over', over, 'errs', errs[:4])
    br.close()
srv.shutdown()

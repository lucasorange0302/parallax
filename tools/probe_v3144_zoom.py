import sys, pathlib, json, datetime as dt, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
exec(open('tools/probe_v3144_head.py').read().split('srv, base')[0].split('from playwright.sync_api import sync_playwright')[1])
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR',
                         timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block', device_scale_factor=3)
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page(); pg.route('https://api.open-meteo.com/**', mock)
    pg.goto(base + '/mobile.html#sites', wait_until='load'); pg.wait_for_timeout(3000)
    pg.evaluate("() => { const f=document.getElementById('firstVisit'); if(f) f.hidden=true; }")
    pg.evaluate("() => document.querySelector('.krmap-frame').scrollIntoView({block:'center'})")
    pg.wait_for_timeout(300)
    box = pg.evaluate("() => { const r=document.querySelector('.krmap-frame').getBoundingClientRect(); return [r.x,r.y,r.width,r.height]; }")
    print('frame', box)
    pg.locator('.krmap-frame').screenshot(path='/workspace/screenshots/v3144probe/p390_map_zoom.png')
    # 이름표 겹침 측정 — 화면 좌표로 상자 비교
    ov = pg.evaluate("""() => {
      const els = [...document.querySelectorAll('#krMapRegions .kr-name, #krMapRegions .kr-num')];
      const boxes = els.map(e => { const r = e.getBoundingClientRect(); return { t: e.textContent, id: e.closest('[data-kr]').getAttribute('data-kr'), l: r.left, tp: r.top, r: r.right, b: r.bottom }; });
      const out = [];
      for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
        const a = boxes[i], b = boxes[j];
        const ix = Math.min(a.r, b.r) - Math.max(a.l, b.l), iy = Math.min(a.b, b.b) - Math.max(a.tp, b.tp);
        if (ix > 0.5 && iy > 0.5) out.push([a.t, a.id, b.t, b.id, Math.round(ix), Math.round(iy)]);
      }
      return out;
    }""")
    print('overlaps', json.dumps(ov, ensure_ascii=False))
    br.close()
srv.shutdown()

import sys, pathlib, json, datetime as dt, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
exec(open('tools/probe_v3144_head.py').read().split('srv, base')[0].split('from playwright.sync_api import sync_playwright')[1])
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR',
                         timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page(); pg.route('https://api.open-meteo.com/**', mock)
    pg.goto(base + '/mobile.html#sites', wait_until='load'); pg.wait_for_timeout(2800)
    print(json.dumps(pg.evaluate("""() => {
      const out = {};
      ['r:34','r:29','r:33','r:25','r:11','r:23','r:31','r:36','r:24'].forEach(k => {
        const g = document.querySelector('#krMap [data-kr="' + k + '"]');
        const d = g.querySelector('.kr-dot').getBoundingClientRect();
        const nm = g.querySelector('.kr-name').getBoundingClientRect();
        out[k] = { dot: [Math.round(d.left), Math.round(d.top), Math.round(d.width)],
                   name: [Math.round(nm.left), Math.round(nm.top), Math.round(nm.width), Math.round(nm.height)],
                   text: g.querySelector('.kr-name').textContent };
      });
      const box = document.querySelector('.krmap-frame').getBoundingClientRect();
      out.frame = [Math.round(box.left), Math.round(box.top), Math.round(box.width), Math.round(box.height)];
      return out;
    }"""), ensure_ascii=False, indent=1))
    br.close()
srv.shutdown()

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
AIM = open('tools/test_v3142.py',encoding='utf-8').read().split('AIM = """')[1].split('"""')[0]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page(); pg.goto(base+'/mobile.html#live', wait_until='load'); pg.wait_for_timeout(2500)
    print('toast0', pg.evaluate("() => (document.getElementById('toast')||{}).textContent"))
    print('arg test', pg.evaluate("(o) => ({ra: o.ra, az: o.az})", {'az': 200, 'alt': 36, 'fov': 95}))
    pg.evaluate(AIM, {'az': 200, 'alt': 36, 'fov': 95})
    pg.wait_for_timeout(900)
    print('toast1', pg.evaluate("() => (document.getElementById('toast')||{}).textContent"))
    print('follow', pg.evaluate("() => JSON.stringify(OneulBam.state.follow)"))
    br.close()
srv.shutdown()

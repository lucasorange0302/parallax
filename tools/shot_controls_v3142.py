import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SHOT = pathlib.Path('/workspace/screenshots/v3142')
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page(); pg.goto(base+'/mobile.html#live', wait_until='load'); pg.wait_for_timeout(2500)
    pg.evaluate("""() => { const b=document.querySelector('#firstVisit [data-fv="keep"]'); if(b) b.click();
       const f=document.getElementById('firstVisit'); if(f) f.hidden=true; }""")
    pg.evaluate("() => document.getElementById('liveToolsBtn').click()")
    pg.wait_for_timeout(900)
    pg.evaluate("() => { const e=document.getElementById('liveCultureBtn'); if(e) e.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(600)
    over = pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth)")
    print('overflow', over)
    pg.screenshot(path=str(SHOT / 'p390_live_controls.png'))
    br.close()
srv.shutdown()

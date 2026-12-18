import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page(); pg.goto(base+'/mobile.html#live', wait_until='load'); pg.wait_for_timeout(2500)
    prof = pg.evaluate("""() => {
      const out=[];
      for (const l of [0,30,80,180,300]) { const row=[]; for (let b=0;b<=40;b+=2){ const v=LiveSky.mwTex(l,b); row.push(Math.round((v[0]+v[1]+v[2])/3)); } out.push([l,row]); }
      return out; }""")
    for l,row in prof: print('l=%s'%l, row)
    print('stats', json.dumps(pg.evaluate("() => LiveSky.mw().last")))
    br.close()
srv.shutdown()

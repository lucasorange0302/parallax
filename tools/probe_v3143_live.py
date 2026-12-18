import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3143probe'); OUT.mkdir(parents=True, exist_ok=True)
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block', device_scale_factor=2)
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');localStorage.setItem('bw.deepExt','0');localStorage.setItem('bw.live.conArt','1');}catch(e){}")
    pg = ctx.new_page()
    errs=[]
    pg.on('pageerror', lambda e: errs.append('pageerror: '+str(e)[:200]))
    pg.on('console', lambda m: errs.append('console: '+m.text[:200]) if m.type=='error' else None)
    pg.goto(base+'/mobile.html#live', wait_until='load'); pg.wait_for_timeout(2500)
    pg.evaluate("() => { const b=document.querySelector('#firstVisit [data-fv=\"keep\"]'); if(b)b.click(); const f=document.getElementById('firstVisit'); if(f)f.hidden=true; }")
    pg.evaluate("() => OneulBam.setViewDate('2026-12-12','22:00')")
    pg.wait_for_timeout(500)
    pg.evaluate("() => LiveSky.setView(0, 50, 68, 0)")
    pg.wait_for_timeout(2500)
    # 별자리 그림 켜기
    pg.evaluate("""() => { const b=document.getElementById('liveArtChip'); if(b && b.getAttribute('aria-pressed')!=='true') b.click(); }""")
    pg.wait_for_timeout(2500)
    pg.evaluate("() => LiveSky.redraw()")
    pg.wait_for_timeout(1200)
    g = pg.evaluate("() => LiveSky.labelGuard()")
    print('guard', g['top'], g['bottom'], 'skipTop', g['skippedTop'], 'skipBottom', g['skippedBottom'], 'boxes', len(g['boxes']))
    inband = [b for b in g['boxes'] if b['y'] < g['top'] or b['y']+b['h'] > g['bottom']]
    print('labels in banned band', len(inband), inband[:5])
    print('art', json.dumps(g['art'], ensure_ascii=False)[:600])
    print('conf', pg.evaluate("() => LiveSky.conLabels().slice(0,5)"))
    pg.screenshot(path=str(OUT/'live_north.png'))
    # 3x crop of top
    pg.screenshot(path=str(OUT/'live_north_top.png'), clip={'x':0,'y':0,'width':390,'height':180})
    br.close()
srv.shutdown()
print('errors', errs[:5])

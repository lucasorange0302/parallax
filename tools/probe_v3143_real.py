import sys, pathlib, json
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
srv=None
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
    pg = ctx.new_page(); errs=[]
    pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.on('console', lambda m: errs.append(m.text[:160]) if m.type=='error' else None)
    pg.goto('https://parallax-kr.vercel.app/mobile.html#sites', wait_until='load')
    pg.wait_for_timeout(9000)
    st = pg.evaluate("() => KrMap.state()")
    print(json.dumps({k: st[k] for k in ['date','loading','failed','scored','siteScored']}, ensure_ascii=False))
    print('top5', json.dumps(sorted([{ 'n': r['name'], 's': r['score'], 'c': None if r['cloud'] is None else round(r['cloud']) } for r in st['regionScores']], key=lambda x: -(x['s'] or 0))[:5], ensure_ascii=False))
    print('note', pg.evaluate("() => document.getElementById('krMapNote').textContent"))
    print('errs', errs[:3])
    pg.screenshot(path='/workspace/screenshots/v3143/live_p390_region_map_real.png')
    br.close()

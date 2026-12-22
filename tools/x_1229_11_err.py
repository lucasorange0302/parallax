import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
SRV = None
if ARG == 'local': SRV, BASE = T.local_server()
else: BASE = ARG.rstrip('/')
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA if hasattr(T,'UA') else None, service_workers='block')
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); localStorage.setItem('bw.deepExt','0'); } catch (e) {}")
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append({'msg': str(e)[:300], 'stack': (e.stack or '')[:1200]}))
    pg.goto(BASE + '/mobile.html#today', wait_until='load')
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1600)
    seq = [('today',1500),('live',1000),('skymap',1000),('catalog',1000),('calendar',1000),('sites',1000),('plan',800),('board',800),('mysky',800),('learn',1000),('guide',800),('glossary',800),('science',800),('records',800),('news',1000),('spacearchive',1000),('notices',800),('lab',900),('manual',800),('mypage',800)]
    for st, w in seq:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(w)
        if st == 'catalog':
            for t in ('const','deep','quiz'):
                pg.evaluate("(t)=>{ const b=document.querySelector('[data-cat-tab=\"'+t+'\"]'); if(b) b.click(); }", t); pg.wait_for_timeout(700)
        if st == 'learn':
            for t in ('curriculum','qna','history','lab'):
                pg.evaluate("(t)=>{ const b=document.querySelector('[data-learn-tab=\"'+t+'\"]'); if(b) b.click(); }", t); pg.wait_for_timeout(800)
        if st == 'lab':
            pg.evaluate("()=>{ document.querySelectorAll('#lab details').forEach(d => d.open = true); }")
            for t in ('exposure','optics','magnitude'):
                pg.evaluate("(t)=>{ const b=document.querySelector('#labTab-'+t); if(b) b.click(); document.querySelectorAll('#lab details').forEach(d => d.open = true); }", t); pg.wait_for_timeout(700)
    print(ARG, 'errors', len(errs))
    for e in errs[:5]: print(json.dumps(e, ensure_ascii=False)[:1500])
    ctx.close(); br.close()
    if SRV: SRV.shutdown()

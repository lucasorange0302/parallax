import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3229')
ARG = sys.argv[1] if len(sys.argv)>1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv)>2 else 'before'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob,fn in [(390,844,True,'mobile.html'),(768,1024,False,'desktop.html'),(1280,800,False,'desktop.html')]:
        ctx, pg, errs = T.open_page(br, ARG, fn, '#plan', viewport=(w,h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1600)
        pg.evaluate("()=>{ const f=document.querySelector('.log-form'); if(f) f.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / f'{TAG}_plan_log_{w}.png'))
        ctx.close()
    ctx, pg, errs = T.open_page(br, ARG, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const f=document.querySelector('.cc-scores'); if(f) f.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / f'{TAG}_today_scores_390.png'))
    ctx.close(); br.close()
print('ok')

import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT=pathlib.Path('/workspace/screenshots/v3222')
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,'https://parallax-kr.vercel.app','mobile.html','#today',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    for st in ['today','catalog','calendar','sites']:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(1000)
        H=pg.evaluate("()=>document.documentElement.scrollHeight")
        for i,y in enumerate([800,1600,2400]):
            if y>H-100: break
            pg.evaluate("(y)=>window.scrollTo(0,y)", y)
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(OUT/f'before_{st}_390_s{i+1}.png'))
    ctx.close(); br.close()
print('done')

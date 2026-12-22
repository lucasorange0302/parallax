import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3231')
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,file,tag in [(768,1024,'mobile.html','today_768'),(1024,768,'desktop.html','live_1024'),(768,1024,'mobile.html','live_768')]:
        st = tag.split('_')[0]
        ctx, pg, errs = T.open_page(br, BASE, file, '#'+st, viewport=(w, h), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1900); pg.screenshot(path=str(OUT / ('before_%s.png' % tag))); ctx.close()
    # license overlay 390 screenshot
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const t=document.getElementById('tabMore'); if(t) t.click(); }"); pg.wait_for_timeout(600)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#moreMenu [data-lic-open]')].find(x=>x.offsetParent!==null); if(b) b.click(); }"); pg.wait_for_timeout(900)
    pg.screenshot(path=str(OUT / 'before_license_390.png')); ctx.close()
    br.close()
print('ok')

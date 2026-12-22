import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3231')
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1024x768 today
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1024, 768), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800); pg.screenshot(path=str(OUT / 'before_today_1024.png')); ctx.close()
    # 1280 today
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800); pg.screenshot(path=str(OUT / 'before_today_1280.png')); ctx.close()
    # red 390 today & live
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True, init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800); pg.screenshot(path=str(OUT / 'before_red_today_390.png'))
    pg.evaluate("()=>{location.hash='#live'}"); pg.wait_for_timeout(1100); pg.screenshot(path=str(OUT / 'before_red_live_390.png')); ctx.close()
    # 390 catalog detail modal
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const c=document.querySelector('.obj-card[data-obj]'); if(c) c.click(); }")
    pg.wait_for_timeout(900); pg.screenshot(path=str(OUT / 'before_modal_390.png')); ctx.close()
    # 390 learn qna
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const b=document.querySelector('[data-learn-tab=\"qna\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(800); pg.screenshot(path=str(OUT / 'before_qna_390.png')); ctx.close()
    br.close()
print('ok')

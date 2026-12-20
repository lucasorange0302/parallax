import sys
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for name, path, vp, mob, op in [('390','mobile.html',(390,844),True,'#tabMore'), ('1280','desktop.html',(1280,800),False,'#btnMore')]:
        ctx, pg, errs = T.open_page(br, base, path, '#today', viewport=vp, mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1300)
        pg.evaluate("(s)=>document.querySelector(s).focus()", op); pg.keyboard.press('Enter'); pg.wait_for_timeout(350)
        pg.evaluate("()=>{const m=document.getElementById('moreMenu'); m.scrollTop=500;}"); pg.wait_for_timeout(120)
        print(name, 'scrolled to', pg.evaluate("()=>document.getElementById('moreMenu').scrollTop"))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(320)
        pg.evaluate("(s)=>document.querySelector(s).focus()", op); pg.keyboard.press('Enter'); pg.wait_for_timeout(350)
        print(name, 'reopen scrollTop', pg.evaluate("()=>document.getElementById('moreMenu').scrollTop"), 'focus', pg.evaluate("()=>document.activeElement.id"))
        # also mouse reopen after scroll
        pg.evaluate("()=>{document.getElementById('moreMenu').scrollTop=400;}")
        pg.keyboard.press('Escape'); pg.wait_for_timeout(320)
        pg.click(op); pg.wait_for_timeout(350)
        print(name, 'mouse reopen scrollTop', pg.evaluate("()=>document.getElementById('moreMenu').scrollTop"))
        ctx.close()
    br.close()
srv.shutdown()

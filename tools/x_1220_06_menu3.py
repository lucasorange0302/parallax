import json, sys
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
ACT = "()=>{const a=document.activeElement; return a?{tag:a.tagName,id:a.id,cls:(a.className||'').toString().slice(0,26),t:(a.innerText||a.getAttribute('aria-label')||'').trim().replace(/\\s+/g,' ').slice(0,20),inMenu:!!(a.closest&&a.closest('#moreMenu'))}:null;}"
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for path, vp, mob, opener in [('mobile.html',(390,844),True,'#tabMore'), ('desktop.html',(1280,800),False,'#btnMore'), ('desktop.html',(768,1024),False,'#btnMore')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=vp, mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1500)
        pg.evaluate("(s)=>{ document.querySelector(s).focus(); }", opener)
        pg.keyboard.press('Enter'); pg.wait_for_timeout(400)
        # tab 30 times; count landings outside menu while menu still open
        out_cnt=0; seq=[]
        for i in range(30):
            pg.keyboard.press('Tab'); pg.wait_for_timeout(35)
            a = pg.evaluate(ACT)
            if not a['inMenu']:
                out_cnt += 1
                if len(seq)<4: seq.append([i+1, a['id'] or a['cls'] or a['tag']])
        # Close and reopen cleanly
        pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
        pg.evaluate("(s)=>{ document.querySelector(s).focus(); }", opener)
        pg.keyboard.press('Enter'); pg.wait_for_timeout(400)
        # focus a menuitem link via JS focus then Enter to navigate
        pg.evaluate("()=>{ document.querySelector('#moreMenu a[href=\"#calendar\"]').focus(); }")
        pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
        after_nav = pg.evaluate(ACT)
        print(path, vp[0], 'tabs_out_of_menu:', out_cnt, seq, '| after menu-link Enter:', after_nav, 'hash', pg.evaluate("()=>location.hash"))
        ctx.close()
    br.close()

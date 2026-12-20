import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
ST = r"""() => { const m=document.getElementById('moreMenu'), b=document.getElementById('btnMore'), t=document.getElementById('tabMore');
  const r=b.getBoundingClientRect(), rt=t.getBoundingClientRect();
  return JSON.stringify({hidden:m.hidden, bExp:b.getAttribute('aria-expanded'), tExp:t.getAttribute('aria-expanded'),
    btnMoreVis: r.width>0 && r.height>0, btnMoreDisp: getComputedStyle(b).display,
    tabMoreVis: rt.width>0 && rt.height>0, scroll: m.scrollTop,
    screen: document.body.dataset.screen, hash: location.hash}); }"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    print('initial', pg.evaluate(ST))
    pg.click('#tabMore'); pg.wait_for_timeout(400)
    print('opened via tabMore', pg.evaluate(ST))
    pg.evaluate("() => { const m=document.getElementById('moreMenu'); m.scrollTop = 600; }")
    pg.wait_for_timeout(100)
    pg.evaluate("() => { document.querySelector('#moreMenu a[href=\"#calendar\"]').click(); }")
    pg.wait_for_timeout(700)
    print('after link click #calendar', pg.evaluate(ST))
    pg.click('#tabMore'); pg.wait_for_timeout(400)
    print('reopened', pg.evaluate(ST))
    # click a data-open item (share card) via tabMore
    pg.evaluate("() => { document.querySelector('#moreMenu [data-open=\"share\"]').click(); }")
    pg.wait_for_timeout(700)
    print('after share click', pg.evaluate(ST), 'focus=', pg.evaluate("()=>{const a=document.activeElement; return (a.id||a.className||a.tagName).toString().slice(0,30);}"))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
    print('after esc share', pg.evaluate(ST), 'focus=', pg.evaluate("()=>{const a=document.activeElement; return (a.id||a.className||a.tagName).toString().slice(0,30);}"))
    # open via tabMore then click outside (on body) -> close & focus?
    pg.click('#tabMore'); pg.wait_for_timeout(300)
    pg.mouse.click(30, 120); pg.wait_for_timeout(400)
    print('after outside click', pg.evaluate(ST), 'focus=', pg.evaluate("()=>{const a=document.activeElement; return (a.id||a.className||a.tagName).toString().slice(0,30);}"))
    ctx.close()
    # desktop: btnMore visible?
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280,800), mobile=False)
    pg.wait_for_timeout(1500)
    print('desktop initial', pg.evaluate(ST))
    ctx.close(); br.close()

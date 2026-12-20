import sys
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#calendar', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const c=document.querySelector('#skcGrid button.skc-day'); c.focus(); }")
    lab = "()=>{const a=document.activeElement; return (a.getAttribute('aria-label')||a.className||a.tagName).slice(0,46);}"
    print('focus0', pg.evaluate(lab))
    for k in ['ArrowRight','ArrowDown','ArrowLeft','Home','End','PageDown']:
        pg.keyboard.press(k); pg.wait_for_timeout(120); print(k, '->', pg.evaluate(lab))
    ctx.close(); br.close()

import json, sys
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#calendar', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1800)
    info = pg.evaluate("""() => { const cells = [...document.querySelectorAll('#skcGrid .skc-day')];
      return JSON.stringify({n: cells.length, sample: cells.slice(0,4).map(c=>({tag:c.tagName, label:c.getAttribute('aria-label'), sel:c.getAttribute('aria-selected'), pressed:c.getAttribute('aria-pressed'), ti:c.getAttribute('tabindex'), cls:c.className.slice(0,40), txt:c.innerText.replace(/\\s+/g,' ').slice(0,40)})),
        focusables: cells.filter(c=>c.tabIndex>=0).length}); }""")
    print(info)
    # keyboard arrow test: focus first cell, press ArrowRight
    pg.evaluate("()=>{ const c=document.querySelector('#skcGrid .skc-day'); if(c) c.focus(); }")
    a0 = pg.evaluate("()=>document.activeElement.getAttribute('aria-label')||document.activeElement.className")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(150)
    a1 = pg.evaluate("()=>document.activeElement.getAttribute('aria-label')||document.activeElement.className")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(600)
    print('focus0', a0, '-> after ArrowRight', a1, '| after Enter hash', pg.evaluate("()=>location.hash"), 'summary', pg.evaluate("()=>{const e=document.querySelector('#skyCalSel'); return e?e.innerText.slice(0,80):''}"))
    ctx.close(); br.close()

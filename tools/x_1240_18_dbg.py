import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    pg.evaluate("()=>{ const b=document.querySelector('#cloudChart .cc-sc[data-abs]'); if(b) b.click(); }")
    pg.wait_for_timeout(1300)
    r = pg.evaluate("""()=>{ const ch=document.querySelector('#cloudChart');
      const sc=[...ch.querySelectorAll('.cc-sc[data-abs]')];
      const all=document.getElementById('ccAllNight'); all.scrollIntoView({block:'center', behavior:'instant'});
      const ar=all.getBoundingClientRect(); const first=sc[0].getBoundingClientRect();
      return JSON.stringify({picked:sc.filter(e=>e.classList.contains('is-picked')).map(e=>e.getAttribute('data-abs')),
        pressed:sc.filter(e=>e.getAttribute('aria-pressed')==='true').length,
        tab0:sc.filter(e=>e.getAttribute('tabindex')==='0').map(e=>e.getAttribute('data-abs')),
        gap: Math.round((first.top-(ar.top+ar.height))*10)/10, over: document.documentElement.scrollWidth-document.documentElement.clientWidth,
        bodyOver: document.body.scrollWidth-document.body.clientWidth}); }""")
    print(r)
    print('errs', errs[:2])
    ctx.close(); br.close(); SRV.shutdown()

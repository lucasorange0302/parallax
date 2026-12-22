import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'; OUT=pathlib.Path('/workspace/screenshots/v3231')
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(768,1024,False),(1280,800,False),(390,844,True)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#records', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2200)
        r = pg.evaluate("""() => {
          const out = [];
          document.querySelectorAll('#records svg *').forEach(el => {
            if (!(el.scrollWidth > el.clientWidth + 2) || el.clientWidth <= 0) return;
            const cs = getComputedStyle(el);
            if (cs.overflowX === 'auto' || cs.overflowX === 'scroll') return;
            out.push({tag: el.tagName, cls: String(el.getAttribute('class')||'').slice(0,24), sw: el.scrollWidth, cw: el.clientWidth, ox: cs.overflowX,
              txt: (el.textContent||'').trim().slice(0,40)});
          });
          return JSON.stringify(out.slice(0,8));
        }""")
        print(w, r)
        pg.screenshot(path=str(OUT / ('before_records_%d.png' % w)))
        ctx.close()
    br.close()

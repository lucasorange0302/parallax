import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, 'https://parallax-kr.vercel.app', 'mobile.html', '#live', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    print(pg.evaluate("""() => [...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden).flatMap(s => [...s.querySelectorAll('.section-head')].map(e => {
      const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
      return {cls: e.className, parent: e.parentElement.className, w: r.width, h: r.height, x: r.x, y: r.y, sw: e.scrollWidth, cw: e.clientWidth, disp: cs.display, pos: cs.position, vis: cs.visibility, op: cs.opacity, html: e.outerHTML.slice(0,120)};
    }))"""))
    ctx.close(); br.close()

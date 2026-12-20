import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
JS = r"""(sel) => { const e = document.querySelector(sel); if (!e) return null; const cs = getComputedStyle(e);
  const r = e.getBoundingClientRect();
  return {cls: e.className, sel: e.getAttribute('aria-selected'), bg: cs.backgroundImage.slice(0,80), bgc: cs.backgroundColor, bd: cs.borderColor, col: cs.color, rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)]}; }"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#news', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    for st, sel in [('news','#hubTab-news'), ('spacearchive','#hubTab-spacearchive'), ('notices','#hubTab-notices'),
                    ('calendar','#hubTab-calendar'), ('sites','#hubTab-sites'), ('plan','#hubTab-plan'),
                    ('board','#hubTab-board'), ('mysky','#hubTab-mysky'), ('learn','#hubTab-learn'),
                    ('guide','#hubTab-guide'), ('glossary','#hubTab-glossary'), ('science','#hubTab-science'), ('records','#hubTab-records')]:
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st); pg.wait_for_timeout(450)
        print(st, json.dumps(pg.evaluate(JS, sel), ensure_ascii=False))
        print('   active tabs:', pg.evaluate("()=>[...document.querySelectorAll('.hub-tab.is-active')].map(e=>e.id)"))
    ctx.close()
    # desktop 768 for news
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#news', viewport=(768,1024), mobile=False)
    pg.wait_for_timeout(1500)
    print('768 news', json.dumps(pg.evaluate(JS, '#hubTab-news'), ensure_ascii=False))
    ctx.close(); br.close()

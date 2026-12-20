import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for st in ['learn','guide','glossary','science','records','calendar','sites','plan','board','mysky','news','spacearchive','notices']:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#'+st,viewport=(390,844),mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1500)
        r=pg.evaluate("""()=>{ const sec=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0];
          const tl=sec.querySelector('.hub-tabs-in'); if(!tl) return null;
          const act=tl.querySelector('.hub-tab.is-active'); if(!act) return null;
          const a=act.getBoundingClientRect(), t=tl.getBoundingClientRect(), c=tl.parentElement.getBoundingClientRect();
          return {st:document.body.dataset.screen, scrollLeft:Math.round(tl.scrollLeft), sw:tl.scrollWidth, cw:tl.clientWidth,
            actL:Math.round(a.left), actR:Math.round(a.right), viewL:Math.round(c.left), viewR:Math.round(c.right),
            visible: a.left>=c.left-1 && a.right<=c.right+1}; }""")
        if r and not r['visible']:
            print('OFFSCREEN', st, r)
        elif r:
            print('ok', st, r['scrollLeft'], r['sw'], r['cw'])
        ctx.close()
    br.close()

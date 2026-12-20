#!/usr/bin/env python3
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
MODE = sys.argv[1] if len(sys.argv)>1 else 'after'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    if MODE=='before': base='https://parallax-kr.vercel.app'; pre='before'
    else: srv, base = T.local_server(); pre='after'
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#science', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(2200)
    d = json.loads(pg.evaluate("""() => { const ds=[...document.querySelectorAll('#principlesList details.principle')]; ds.forEach(x=>x.open=true);
      const f=[...document.querySelectorAll('#principlesList code.p-formula')].find(x=>/500/.test(x.innerText));
      return JSON.stringify({n: ds.length, formula: f ? f.innerText : null, titles: [...document.querySelectorAll('#principlesList summary')].slice(0,3).map(x=>x.innerText)}); }"""))
    print(d)
    pg.wait_for_timeout(300)
    f = pg.evaluate("""() => { const f=[...document.querySelectorAll('#principlesList code.p-formula')].find(x=>/500/.test(x.innerText)); if(!f) return null; const r=f.getBoundingClientRect(); window.scrollTo(0, window.scrollY + r.top - 300); return JSON.stringify({x:r.left, y:r.top, w:r.width, h:r.height}); }""")
    pg.wait_for_timeout(300)
    rr = json.loads(pg.evaluate("() => { const f=[...document.querySelectorAll('#principlesList code.p-formula')].find(x=>/500/.test(x.innerText)); const r=f.getBoundingClientRect(); return JSON.stringify({x:Math.max(0,r.left-4), y:Math.max(0,r.top-4), width:r.width+8, height:r.height+8}); }"))
    pg.screenshot(path='/workspace/screenshots/v3201/%s_science_500_390.png' % pre, clip=rr)
    ctx.close()
    if MODE!='before': srv.shutdown()
    br.close()
print('ok')

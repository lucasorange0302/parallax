import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox']); srv, base=T.local_server()
    ctx,pg,errs=T.open_page(br,base,'mobile.html','#skymap',viewport=(390,844),mobile=True)
    pg.wait_for_timeout(1800)
    print('skymap state', pg.evaluate("""() => JSON.stringify({hash:location.hash, vis:[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden).map(s=>s.id),
      dock: (()=>{const d=document.querySelector('.tm-dock'); if(!d) return null; const r=d.getBoundingClientRect(); return [Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)];})(),
      dockAll: [...document.querySelectorAll('.tm-dock')].length})"""))
    ctx.close()
    ctx,pg,errs=T.open_page(br,base,'mobile.html','#lab',viewport=(390,844),mobile=True)
    pg.wait_for_timeout(1800)
    print('lab state', pg.evaluate("""() => JSON.stringify({hash:location.hash, vis:[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden).map(s=>s.id),
      ex: (()=>{const d=document.querySelector('.explain'); if(!d) return null; const r=d.getBoundingClientRect(); return [Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)];})(),
      exAll: [...document.querySelectorAll('.explain')].map(e=>{const r=e.getBoundingClientRect(); return [Math.round(r.width),Math.round(r.height), e.closest('section')? e.closest('section').id:'' ]})})"""))
    ctx.close(); srv.shutdown(); br.close()

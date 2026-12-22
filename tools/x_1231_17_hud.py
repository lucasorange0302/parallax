import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
JS = r"""() => {
  const hud = document.querySelector('.live-hud-top'); if (!hud) return 'none';
  const kids = [...hud.children].filter(e => e.getClientRects().length).map(e => { const r=e.getBoundingClientRect(); const cs=getComputedStyle(e);
    return {id:e.id, cls:String(e.className).slice(0,30), t:(e.innerText||'').trim().slice(0,10), x:Math.round(r.x), y:Math.round(r.y), w:Math.round(r.width), h:Math.round(r.height), pe:cs.pointerEvents, pos:cs.position}; });
  const cs = getComputedStyle(hud);
  return JSON.stringify({gap: cs.gap, rowGap: cs.rowGap, colGap: cs.columnGap, top: cs.top, kids});
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#live', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        print(w, pg.evaluate(JS))
        ctx.close()
    br.close(); SRV.shutdown()

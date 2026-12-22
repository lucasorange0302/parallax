import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
JS = r"""() => {
  const c = document.getElementById('liveSensorChip'); const r = c.getBoundingClientRect();
  const cx = r.left + r.width/2, cy = r.top + r.height/2;
  const pts = [-19,-12,-7,0,7,12,19].map(d => { const e = document.elementFromPoint(cx, cy + d);
    return {dy:d, tag: e ? e.tagName : null, id: e ? e.id : '', cls: e ? String(e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className).slice(0,30) : ''}; });
  const chips = [...document.querySelectorAll('#view-live .live-deep-chip, #view-live .live-chip, #view-live [id*=Chip], section[data-view]:not([hidden]) .live-deep-chip')].filter(e=>e.getClientRects().length).map(e => { const q=e.getBoundingClientRect(); const cs=getComputedStyle(e);
    return {id:e.id, cls:String(e.className).slice(0,28), t:(e.innerText||'').trim().slice(0,12), x:Math.round(q.x), y:Math.round(q.y), w:Math.round(q.width), h:Math.round(q.height), pos:cs.position, top:cs.top, right:cs.right}; });
  return JSON.stringify({sensor:[Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)], pts, chips});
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

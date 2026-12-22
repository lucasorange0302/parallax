import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server() if len(sys.argv) < 2 or sys.argv[1] == 'local' else (None, sys.argv[1].rstrip('/'))
HIT = r"""(sel) => JSON.stringify([...document.querySelectorAll(sel)].filter(e => e.getClientRects().length).map(e => {
  e.scrollIntoView({block:'center', behavior:'instant'});
  const r = e.getBoundingClientRect(); const cx = r.left + r.width/2; const okp = x => !!x && (x === e || e.contains(x));
  let top = r.top + r.height/2, bot = top;
  for (let y = r.top + r.height/2 - 0.5; y > r.top - 25; y -= 0.5) { if (okp(document.elementFromPoint(cx, y))) top = y; else break; }
  for (let y = r.top + r.height/2 + 0.5; y < r.bottom + 25; y += 0.5) { if (okp(document.elementFromPoint(cx, y))) bot = y; else break; }
  const cx2 = cx + 19, cx3 = cx - 19;
  const okx = (x) => !!x && (x === e || e.contains(x));
  const hx = {l: okx(document.elementFromPoint(cx3, r.top + r.height/2)), r: okx(document.elementFromPoint(cx2, r.top + r.height/2))};
  return {w: Math.round(r.width), h: Math.round(r.height), hitH: Math.round(bot - top), hitLR: hx, t: (e.innerText||'').trim().slice(0,22), cls: e.className};
}))"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#catalog', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        pg.evaluate("()=>{ const e=document.querySelector('#catalog .obj-card'); if(e) e.click(); }")
        pg.wait_for_timeout(1300)
        try: pg.wait_for_selector('#modal a.sg-link:not([hidden])', timeout=5000)
        except Exception: pass
        print(w, pg.evaluate(HIT, '#modal a.sg-link, #modal a.cp-link'))
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()

import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = [];
  vis.querySelectorAll('.dd-title, .event-body strong').forEach(el => {
    if (el.closest('[hidden]')) return;
    const range = document.createRange(); const ls = [];
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) {
      for (let i = 0; i < n.nodeValue.length; i++) {
        range.setStart(n, i); range.setEnd(n, i + 1);
        const b = range.getBoundingClientRect();
        let L = ls.find(x => Math.abs(x.y - b.top) <= 2);
        if (!L) { L = {y: b.top, t: ''}; ls.push(L); }
        L.t += n.nodeValue[i];
      }
    }
    const lines = ls.map(x => x.t.trim()).filter(Boolean);
    if (lines.length >= 2) out.push({cls: el.className, lines});
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    for w,h,mob in [(360,800,True),(390,844,True),(768,1024,False),(1024,768,False),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in ['today','calendar']:
            pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(700)
            rows = json.loads(pg.evaluate(JS))
            short = [r for r in rows if len(r['lines'][-1].replace(' ','')) <= 3]
            print(w, st, 'titles2+', len(rows), 'shortLast', len(short), [r['lines'][-1] for r in short][:5])
        ctx.close()
    br.close(); srv.shutdown()

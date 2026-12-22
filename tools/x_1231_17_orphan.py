import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
ORPH = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; if (!vis) return '[]';
  const out = [];
  const els = vis.querySelectorAll('h1,h2,h3,h4,p,li,summary');
  for (const el of els) {
    if (el.closest('[hidden]') || el.closest('details:not([open])')) continue;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const r = el.getBoundingClientRect(); if (r.width < 40 || r.height < 10) continue;
    const t = (el.innerText||'').trim(); if (t.length < 12) continue;
    // only leaf-ish text blocks
    if (el.querySelector('p,li,h1,h2,h3,div')) continue;
    const range = document.createRange(); range.selectNodeContents(el);
    const rects = [...range.getClientRects()].filter(x => x.width > 1 && x.height > 1);
    if (rects.length < 2) continue;
    // group by line (top)
    const lines = [];
    for (const x of rects) {
      let line = lines.find(l => Math.abs(l.top - x.top) < 6);
      if (!line) { line = {top: x.top, l: x.left, r: x.right}; lines.push(line); }
      else { line.l = Math.min(line.l, x.left); line.r = Math.max(line.r, x.right); }
    }
    if (lines.length < 2) continue;
    lines.sort((a,b)=>a.top-b.top);
    const widths = lines.map(l => l.r - l.l);
    const last = widths[widths.length-1], max = Math.max(...widths);
    if (last / max < 0.16 && t.length >= 16) out.push({tag: el.tagName, cls: String(el.className).slice(0,26), last: Math.round(last), max: Math.round(max),
      lines: lines.length, t: t.replace(/\s+/g,' ').slice(0, 44)});
  }
  return JSON.stringify(out.slice(0, 20));
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(360,800,True),(390,844,True),(768,1024,False),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        for st in ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('live','skymap','sites','spacearchive','news','catalog','learn') else 950)
            r = json.loads(pg.evaluate(ORPH))
            if r: print(w, st, len(r), json.dumps(r[:5], ensure_ascii=False)[:600], flush=True)
        ctx.close()
    br.close()

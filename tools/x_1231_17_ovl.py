import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3231')
JS = r"""(needle) => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  const out = [];
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue||'').trim();
    if (!t.includes(needle)) continue;
    const el = n.parentElement; const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    out.push({t: t.slice(0,40), tag: el.tagName, cls: String(el.className).slice(0,30), rect: [Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)],
      fs: cs.fontSize, lh: cs.lineHeight, disp: cs.display, parent: el.parentElement.tagName+'.'+String(el.parentElement.className).slice(0,24),
      html: el.outerHTML.slice(0,260)});
  }
  return JSON.stringify(out.slice(0,6));
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    for needle in ['2026.12.22', '다음 천문 이벤트', '2028.12.31', '18일', '구름·강수 예보']:
        print(needle, pg.evaluate(JS, needle))
    for loc, f in [('2026.12.22', 'before_caldate_390.png'), ('구름·강수 예보', 'before_calnote_390.png')]:
        pg.evaluate("""(s)=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(x=>!x.hidden)[0];
          const w=document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
          while((n=w.nextNode())){ if((n.nodeValue||'').includes(s)){ n.parentElement.scrollIntoView({block:'center'}); break; } } }""", loc)
        pg.wait_for_timeout(350)
        pg.screenshot(path=str(OUT / f))
    ctx.close(); br.close()
print('done')

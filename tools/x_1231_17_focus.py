import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

STYLE = r"""() => {
  const e = document.activeElement; if (!e || e === document.body) return null;
  const cs = getComputedStyle(e);
  return {tag: e.tagName, id: e.id, cls: String(e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className).slice(0, 34),
    txt: (e.innerText || e.getAttribute('aria-label') || e.getAttribute('title') || e.getAttribute('placeholder') || '').trim().replace(/\s+/g,' ').slice(0, 22),
    outline: cs.outlineStyle + ' ' + cs.outlineWidth, shadow: cs.boxShadow !== 'none', bg: cs.backgroundColor,
    border: cs.borderColor, fv: e.matches(':focus-visible'),
    rect: (()=>{const r=e.getBoundingClientRect(); return [Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)];})()};
}"""

def walk(pg, label, n=70):
    bad = []
    seen = []
    for i in range(n):
        pg.keyboard.press('Tab')
        pg.wait_for_timeout(30)
        st = pg.evaluate(STYLE)
        if not st: continue
        key = (st['tag'], st['id'], st['cls'], st['txt'])
        if key in seen: break
        seen.append(key)
        # visible focus: outline not none OR shadow OR ...
        o_sty = st['outline'].split(' ')[0]
        if (o_sty == 'none' or o_sty == '') and not st['shadow']:
            # could still be styled via background/border/outline-offset; report
            bad.append(st)
    print('FOCUS', label, 'visited', len(seen), 'suspicious', len(bad), json.dumps(bad[:6], ensure_ascii=False)[:800], flush=True)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(1280, 800, False), (390, 844, True)]:
        ctx, pg, errs = T.open_page(br, BASE, 'desktop.html' if not mob else 'mobile.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        for st in ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky', 'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); document.body.focus(); }", st)
            pg.wait_for_timeout(800 if st not in ('live','skymap','catalog','sites','spacearchive','news','learn') else 1000)
            walk(pg, '%d:%s' % (w, st), 45 if w == 1280 else 30)
        ctx.close()
    br.close()

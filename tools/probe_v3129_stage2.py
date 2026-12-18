import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3129-probe')
VARIANTS = {
 'A': 'html[data-layout="desktop"] .tm-dock-live{align-self:start;}',
 'B': 'html[data-layout="desktop"] .tm-dock-live{align-self:start;} html[data-layout="desktop"] .live-stage{aspect-ratio:auto;align-self:stretch;max-height:72vh;}',
}
srv, BASE = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for name, css in VARIANTS.items():
        for (w,h,tag) in [(1280,800,'d1280'),(1024,768,'t1024'),(1440,900,'d1440')]:
            ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#live', viewport=(w,h), mobile=False)
            pg.wait_for_timeout(2200)
            pg.evaluate("""() => { ['bwSplash','bwWelcome'].forEach(id => { const e = document.getElementById(id); if (e && e.parentNode) e.parentNode.removeChild(e); }); const ck = document.querySelector('.cookie-float, #cookieFloat'); if (ck) ck.style.display = 'none'; }""")
            pg.add_style_tag(content=css)
            pg.wait_for_timeout(900)
            m = pg.evaluate("""() => { const g = id => { const e = document.getElementById(id) || document.querySelector(id); if (!e) return null; const r = e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; };
              const dock = document.querySelector('.tm-dock-live');
              return {stage: g('liveStage'), dock: dock ? [Math.round(dock.getBoundingClientRect().width), Math.round(dock.getBoundingClientRect().height)] : null, sec: g('live'), ov: document.documentElement.scrollWidth - document.documentElement.clientWidth}; }""")
            print(name, tag, m, 'errs', errs[:2])
            pg.evaluate("() => window.scrollTo(0, document.getElementById('live').offsetTop)")
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(OUT/('stage-%s-%s.png' % (name, tag))))
            ctx.close()
    br.close()
srv.shutdown(); print('done')

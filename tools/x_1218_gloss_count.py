"""용어사전 행 수·두 줄 행 수 실측 (390)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path('tools').resolve()))
import test_v38 as T
from playwright.sync_api import sync_playwright

TARGET = sys.argv[1] if len(sys.argv) > 1 else 'local'
if TARGET == 'live':
    base, srv, tag = 'https://parallax-kr.vercel.app', None, 'before'
else:
    srv, base = T.local_server()
    tag = 'after'

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for w in (390, 320, 768):
        mob = w < 700
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#glossary',
                                    viewport=(w, 844 if mob else 1024), mobile=mob)
        pg.wait_for_timeout(900)
        d = json.loads(pg.evaluate("""() => {
          const items = [...document.querySelectorAll('#glossaryList .gloss-item')];
          const hs = items.map(i => i.getBoundingClientRect().height);
          const s = items[0] && items[0].querySelector('summary');
          return JSON.stringify({n: items.length, two: hs.filter(h => h > 50).length,
            max: Math.round(Math.max.apply(null, hs)), min: Math.round(Math.min.apply(null, hs)),
            after: s ? getComputedStyle(s, '::after').content : null,
            before: s ? getComputedStyle(s, '::before').content : null,
            align: s ? getComputedStyle(s).alignItems : null});
        }"""))
        print('[%s] %dpx 용어 %d행 · 두 줄 이상 %d행 · 높이 %d~%d · ::before %s · ::after %s · align %s'
              % (tag, w, d['n'], d['two'], d['min'], d['max'], d['before'], d['after'], d['align']))
        ctx.close()
    br.close()
if srv:
    srv.shutdown()

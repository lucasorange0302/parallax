import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
from test_v3143 import open_page
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs, _ = open_page(br, base, '#live', art=True)
    pg.evaluate("() => OneulBam.setViewDate('2026-12-12','22:00')")
    pg.wait_for_timeout(400)
    pg.evaluate("""() => { window.__calls = [];
      const orig = CanvasRenderingContext2D.prototype.drawImage;
      CanvasRenderingContext2D.prototype.drawImage = function (img) {
        if (img && img.tagName === 'CANVAS') {
          window.__calls.push({ w: img.width, h: img.height, a: this.globalAlpha,
            t: [this.getTransform().a, this.getTransform().b, this.getTransform().c,
                this.getTransform().d, this.getTransform().e, this.getTransform().f].map(v => Math.round(v * 100) / 100) });
        }
        return orig.apply(this, arguments);
      }; }""")
    pg.evaluate("() => LiveSky.setView(0, 50, 46, 0)")
    pg.wait_for_timeout(1200)
    print(json.dumps(pg.evaluate("() => window.__calls.slice(0,6)"), ensure_ascii=False))
    print('n', pg.evaluate("() => window.__calls.length"))
    br.close()
srv.shutdown()

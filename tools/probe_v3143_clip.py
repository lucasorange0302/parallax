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
    pg.evaluate("""() => { window.__mt = []; window.__clip = 0;
      const mt = CanvasRenderingContext2D.prototype.moveTo;
      const lt = CanvasRenderingContext2D.prototype.lineTo;
      const cp = CanvasRenderingContext2D.prototype.clip;
      CanvasRenderingContext2D.prototype.moveTo = function (x, y) {
        if (window.__mt.length < 12) window.__mt.push(['M', x, y, isFinite(x), isFinite(y)]);
        return mt.apply(this, arguments); };
      CanvasRenderingContext2D.prototype.lineTo = function (x, y) {
        if (window.__mt.length < 12) window.__mt.push(['L', x, y, isFinite(x), isFinite(y)]);
        return lt.apply(this, arguments); };
      CanvasRenderingContext2D.prototype.clip = function () {
        if (window.__mt.length < 12) window.__mt.push(['clip']);
        window.__clip++;
        return cp.apply(this, arguments); }; }""")
    pg.evaluate("() => LiveSky.setView(0, 50, 46, 0)")
    pg.wait_for_timeout(1200)
    print(json.dumps(pg.evaluate("() => ({mt: window.__mt, clip: window.__clip})"), ensure_ascii=False))
    br.close()
srv.shutdown()

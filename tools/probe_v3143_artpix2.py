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
    pg.evaluate("() => LiveSky.setView(0, 50, 46, 0)")
    pg.wait_for_timeout(1600)
    res = pg.evaluate("""() => {
      const cv = document.getElementById('liveCanvas'), g = cv.getContext('2d');
      function snap() { return g.getImageData(0, 0, cv.width, cv.height).data; }
      const log = {};
      ConArt.set(true); LiveSky.setView(null, null, 46, 0);
      log.a_on = ConArt.on; log.a_art = LiveSky.labelGuard().art.length;
      const A = snap();
      ConArt.set(false); LiveSky.setView(null, null, 46, 0);
      log.b_on = ConArt.on; log.b_art = LiveSky.labelGuard().art.length;
      const B = snap();
      let n = 0, maxd = 0, minx = 1e9, miny = 1e9, maxx = -1, maxy = -1;
      for (let i = 0, p = 0; i < A.length; i += 4, p++) {
        const d = Math.abs(A[i]-B[i]) + Math.abs(A[i+1]-B[i+1]) + Math.abs(A[i+2]-B[i+2]);
        if (d > 8) { n++; if (d > maxd) maxd = d; const x = p % cv.width, y = (p - x) / cv.width;
          if (x < minx) minx = x; if (x > maxx) maxx = x; if (y < miny) miny = y; if (y > maxy) maxy = y; }
      }
      log.diff = n; log.maxd = maxd; log.box = [minx, miny, maxx, maxy]; log.cv = [cv.width, cv.height];
      return log;
    }""")
    print(json.dumps(res, ensure_ascii=False))
    br.close()
srv.shutdown()

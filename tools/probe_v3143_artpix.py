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
    pg.wait_for_timeout(1800)
    res = pg.evaluate("""() => {
      const cv = document.getElementById('liveCanvas');
      const ctx2 = cv.getContext('2d');
      function snap() { return ctx2.getImageData(0, 0, cv.width, cv.height).data; }
      const on = snap();
      document.getElementById('liveArtChip').click();   // OFF
      LiveSky.redraw();
      // 강제로 한 프레임 그리기 — redraw 는 rAF 라 기다려야 하므로 여기선 동기 setView 사용
      LiveSky.setView(null, null, 46, 0);
      const off = snap();
      document.getElementById('liveArtChip').click();   // ON
      LiveSky.setView(null, null, 46, 0);
      let n = 0, minx = 1e9, miny = 1e9, maxx = -1, maxy = -1, maxd = 0;
      for (let i = 0, p = 0; i < on.length; i += 4, p++) {
        const d = Math.abs(on[i]-off[i]) + Math.abs(on[i+1]-off[i+1]) + Math.abs(on[i+2]-off[i+2]);
        if (d > 6) { n++; if (d > maxd) maxd = d;
          const x = p % cv.width, y = (p - x) / cv.width;
          if (x < minx) minx = x; if (x > maxx) maxx = x;
          if (y < miny) miny = y; if (y > maxy) maxy = y; }
      }
      return { n: n, maxd: maxd, box: [minx, miny, maxx, maxy], w: cv.width, h: cv.height,
               art: LiveSky.labelGuard().art };
    }""")
    print(json.dumps(res, ensure_ascii=False))
    br.close()
srv.shutdown()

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
    pg.wait_for_timeout(1500)
    print(json.dumps(pg.evaluate("""() => {
      const cv = document.getElementById('liveCanvas'), g = cv.getContext('2d');
      function snap() { return g.getImageData(0, 0, cv.width, cv.height).data; }
      const A = snap();
      const t = ConArt.tinted('Cep', ConArt.image('Cep'), '#cfe0ff');
      g.save();
      g.beginPath(); g.moveTo(200, 600); g.lineTo(400, 600); g.lineTo(400, 900); g.closePath(); g.clip();
      g.setTransform(2, 0, 0, 2, 200, 600);
      g.globalCompositeOperation = 'source-over';
      g.globalAlpha = 0.26;
      g.drawImage(t, 0, 0, 256, 256);
      g.restore();
      const B = snap();
      let n = 0, maxd = 0;
      for (let i = 0; i < A.length; i += 4) {
        const d = Math.abs(A[i]-B[i]) + Math.abs(A[i+1]-B[i+1]) + Math.abs(A[i+2]-B[i+2]);
        if (d > 8) { n++; if (d > maxd) maxd = d; }
      }
      return { diff: n, maxd: maxd, alpha: g.globalAlpha };
    }"""), ensure_ascii=False))
    br.close()
srv.shutdown()

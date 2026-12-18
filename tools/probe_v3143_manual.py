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
    res = pg.evaluate("""() => {
      const cv = document.getElementById('liveCanvas'), g = cv.getContext('2d');
      const it = ConArt.item('Cep'), im = ConArt.image('Cep'), aff = ConArt.affine(it);
      const t = ConArt.tinted('Cep', im, '#cfe0ff');
      function snap() { return g.getImageData(0, 0, cv.width, cv.height).data; }
      const before = snap();
      // 화면 가운데에 그냥 크게 그려 보기(변환 없이)
      g.save(); g.globalAlpha = 1; g.drawImage(t, 100, 100, 320, 320); g.restore();
      const after = snap();
      let n = 0;
      for (let i = 0; i < before.length; i += 4) if (Math.abs(before[i]-after[i]) > 5) n++;
      // 이제 아핀 변환으로 그려 보기
      const b2 = snap();
      const px = [[0,0],[320,0],[320,320],[0,320]].map(p => ConArt.pixelSky(it, aff, p[0], p[1]));
      return { plainDiff: n, corners: px, dpr: (window.devicePixelRatio||1), cvw: cv.width, cvh: cv.height };
    }""")
    print(json.dumps(res, ensure_ascii=False)[:800])
    br.close()
srv.shutdown()

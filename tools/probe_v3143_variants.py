import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
from test_v3143 import open_page
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs, _ = open_page(br, base, '#live', art=True)
    pg.wait_for_timeout(1500)
    print(json.dumps(pg.evaluate("""() => {
      const cv = document.getElementById('liveCanvas'), g = cv.getContext('2d');
      function snap() { return g.getImageData(0, 0, cv.width, cv.height).data; }
      function diff(A, B) { let n=0; for (let i=0;i<A.length;i+=4) if (Math.abs(A[i]-B[i])+Math.abs(A[i+1]-B[i+1])+Math.abs(A[i+2]-B[i+2])>8) n++; return n; }
      const t = ConArt.tinted('Cep', ConArt.image('Cep'), '#cfe0ff');
      const out = {};
      let A = snap();
      // 1) 클립만 + fillRect
      g.save(); g.beginPath(); g.moveTo(200,600); g.lineTo(400,600); g.lineTo(400,900); g.closePath(); g.clip();
      g.fillStyle = '#ffffff'; g.globalAlpha = 0.5; g.fillRect(200,600,200,300); g.restore();
      out.clipFill = diff(A, snap());
      A = snap();
      // 2) 클립 + drawImage(알파 1, 변환 없음)
      g.save(); g.beginPath(); g.moveTo(20,300); g.lineTo(220,300); g.lineTo(220,600); g.closePath(); g.clip();
      g.globalAlpha = 1; g.drawImage(t, 20, 300, 200, 300); g.restore();
      out.clipImg = diff(A, snap());
      A = snap();
      // 3) 변환만 + drawImage(알파 1)
      g.save(); g.setTransform(1.5, 0, 0, 1.5, 20, 300); g.globalAlpha = 1;
      g.drawImage(t, 0, 0, 200, 200); g.restore();
      out.transformImg = diff(A, snap());
      A = snap();
      // 4) 클립 + setTransform + drawImage 알파 .26
      g.save(); g.beginPath(); g.moveTo(20,300); g.lineTo(220,300); g.lineTo(220,600); g.closePath(); g.clip();
      g.setTransform(1.5, 0, 0, 1.5, 20, 300); g.globalAlpha = 0.26;
      g.drawImage(t, 0, 0, 200, 200); g.restore();
      out.clipTransformImg26 = diff(A, snap());
      return out;
    }"""), ensure_ascii=False))
    br.close()
srv.shutdown()

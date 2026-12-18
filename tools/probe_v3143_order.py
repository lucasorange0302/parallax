import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    pg = br.new_page(); pg.goto('about:blank')
    print(json.dumps(pg.evaluate("""() => {
      const cv = document.createElement('canvas'); cv.width = 200; cv.height = 200;
      const g = cv.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0,0,200,200);
      const src = document.createElement('canvas'); src.width = 50; src.height = 50;
      const s = src.getContext('2d'); s.fillStyle = '#fff'; s.fillRect(0,0,50,50);
      function snap(){return g.getImageData(0,0,200,200).data;}
      function diff(A,B){let n=0;for(let i=0;i<A.length;i+=4) if (A[i]!==B[i]) n++; return n;}
      const out = {};
      let A = snap();
      // 변환 먼저 → 이미지 좌표로 클립 → drawImage
      g.save(); g.setTransform(2,0,0,2,40,40);
      g.beginPath(); g.moveTo(0,0); g.lineTo(50,0); g.lineTo(50,50); g.closePath(); g.clip();
      g.drawImage(src, 0, 0, 50, 50); g.restore();
      out.tf_then_clip = diff(A, snap());
      A = snap();
      g.save(); g.setTransform(2,0,0,2,40,40); g.globalAlpha = 0.5;
      g.beginPath(); g.rect(0,0,50,50); g.clip(); g.drawImage(src, 0, 0, 50, 50); g.restore();
      out.tf_clip_alpha = diff(A, snap());
      return out;
    }"""), ensure_ascii=False))
    br.close()
srv.shutdown()

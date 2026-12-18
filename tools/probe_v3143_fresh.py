import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    pg = br.new_page()
    pg.goto('about:blank')
    print(json.dumps(pg.evaluate("""() => {
      const cv = document.createElement('canvas'); cv.width = 200; cv.height = 200;
      const g = cv.getContext('2d');
      g.fillStyle = '#000'; g.fillRect(0,0,200,200);
      const src = document.createElement('canvas'); src.width = 50; src.height = 50;
      const s = src.getContext('2d'); s.fillStyle = '#fff'; s.fillRect(0,0,50,50);
      function snap() { return g.getImageData(0,0,200,200).data; }
      function diff(A,B){let n=0;for(let i=0;i<A.length;i+=4) if (A[i]!==B[i]) n++; return n;}
      const out = {};
      let A = snap();
      g.save(); g.beginPath(); g.rect(20,20,100,100); g.clip(); g.drawImage(src, 20, 20, 100, 100); g.restore();
      out.clip_only = diff(A, snap());
      A = snap();
      g.save(); g.beginPath(); g.rect(20,20,100,100); g.clip(); g.setTransform(1,0,0,1,20,20); g.drawImage(src, 0, 0, 100, 100); g.restore();
      out.clip_tf = diff(A, snap());
      A = snap();
      g.save(); g.beginPath(); g.rect(20,20,100,100); g.clip(); g.setTransform(2,0,0,2,40,40); g.drawImage(src, 0, 0, 50, 50); g.restore();
      out.clip_tf2 = diff(A, snap());
      A = snap();
      g.save(); g.beginPath(); g.rect(220,220,10,10); g.clip(); g.setTransform(2,0,0,2,40,40); g.drawImage(src, 0, 0, 50, 50); g.restore();
      out.emptyclip = diff(A, snap());
      out.version = navigator.userAgent;
      return out;
    }"""), ensure_ascii=False))
    br.close()
srv.shutdown()

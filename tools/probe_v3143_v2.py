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
      function run(name, fn) { const A = snap(); fn(); out[name] = diff(A, snap()); }
      run('5_clip_tf_a1', () => { g.save(); g.beginPath(); g.moveTo(20,300); g.lineTo(220,300); g.lineTo(220,600); g.closePath(); g.clip();
        g.setTransform(1.5,0,0,1.5,20,300); g.globalAlpha = 1; g.drawImage(t,0,0,200,200); g.restore(); });
      run('6_tf_a026', () => { g.save(); g.setTransform(1.5,0,0,1.5,20,300); g.globalAlpha = 0.26; g.drawImage(t,0,0,200,200); g.restore(); });
      run('7_clip_a026', () => { g.save(); g.beginPath(); g.moveTo(20,300); g.lineTo(220,300); g.lineTo(220,600); g.closePath(); g.clip();
        g.globalAlpha = 0.26; g.drawImage(t,20,300,200,300); g.restore(); });
      run('8_clip_tf_scale2_a026', () => { g.save(); g.beginPath(); g.moveTo(40,600); g.lineTo(440,600); g.lineTo(440,1200); g.closePath(); g.clip();
        g.setTransform(3,0,0,3,40,600); g.globalAlpha = 0.26; g.drawImage(t,0,0,200,200); g.restore(); });
      out.alpha_now = g.globalAlpha;
      return out;
    }"""), ensure_ascii=False))
    br.close()
srv.shutdown()

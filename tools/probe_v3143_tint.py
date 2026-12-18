import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
from test_v3143 import open_page
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs, _ = open_page(br, base, '#live', art=True)
    pg.wait_for_timeout(1200)
    print(json.dumps(pg.evaluate("""() => {
      const it = ConArt.item('Cep'), im = ConArt.image('Cep');
      const t = ConArt.tinted('Cep', im, '#cfe0ff');
      const c = document.createElement('canvas'); c.width = t.width; c.height = t.height;
      const g = c.getContext('2d'); g.drawImage(t, 0, 0);
      const d = g.getImageData(0, 0, c.width, c.height).data;
      let n = 0, sum = 0;
      for (let i = 0; i < d.length; i += 4) if (d[i+3] > 10) { n++; sum += d[i+3]; }
      return { w: t.width, h: t.height, opaque: n, meanA: Math.round(sum / Math.max(1, n)),
               sample: [d[0], d[1], d[2], d[3], d[4], d[5], d[6], d[7]],
               imgOk: !!im, nat: im ? [im.naturalWidth, im.naturalHeight] : null };
    }"""), ensure_ascii=False))
    br.close()
srv.shutdown()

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
    pg.evaluate("() => { const c=window.SKY_DATA.constellations.find(x=>x.abbr==='Cep'); OneulBam.aimRaDec(c.raH*15, c.decD, c.name); }")
    pg.wait_for_timeout(1600)
    pg.evaluate("() => { LiveSky.aimClear(true); LiveSky.setView(null,null,26,0); }")
    pg.wait_for_timeout(1200)
    out = pg.evaluate("""() => {
      const it = ConArt.item('Cep'), aff = ConArt.affine(it);
      const W = window.innerWidth, H = window.innerHeight;
      const st = LiveSky.state();
      // 픽셀 → 화면: 앱의 projectVec 을 직접 부를 수 없으니 pixelSky + 간단 투영으로 근사하지 않고,
      // 앱 내부 상태(az/alt/fov)로 별자리 중심의 화면 위치를 hits 로 확인
      const label = LiveSky.conLabels().filter(x=>x.abbr==='Cep');
      const info = LiveSky.labelGuard().art.filter(x=>x.abbr==='Cep');
      return { state: {az: st.az, alt: st.alt, fov: st.fov}, label: label, info: info,
               w: it.w, h: it.h, anchors: it.a, img: (function(){ const im = ConArt.image('Cep'); return im ? [im.naturalWidth, im.naturalHeight] : null; })() };
    }""")
    print(json.dumps(out, ensure_ascii=False))
    canvas_box = pg.evaluate("() => { const r=document.getElementById('liveCanvas').getBoundingClientRect(); return [r.width,r.height]; }")
    print('canvas', canvas_box)
    # 캔버스 픽셀에서 밝은 픽셀 수(별 제외하고 넓은 밝기) — 예술 그림이 그려졌는지
    print('bright', pg.evaluate("""() => { const cv=document.getElementById('liveCanvas');
      const c=cv.getContext('2d'); const d=c.getImageData(0,0,cv.width,cv.height).data;
      let n=0; for (let i=0;i<d.length;i+=4){ const s=d[i]+d[i+1]+d[i+2]; if (s>150 && s<400) n++; }
      return n; }"""))
    br.close()
srv.shutdown()

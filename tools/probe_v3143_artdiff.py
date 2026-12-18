import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
OUT = pathlib.Path('/workspace/screenshots/v3143probe'); OUT.mkdir(parents=True, exist_ok=True)
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block', device_scale_factor=2)
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');localStorage.setItem('bw.deepExt','0');localStorage.setItem('bw.live.conArt','1');}catch(e){}")
    pg = ctx.new_page(); pg.goto(base+'/mobile.html#live', wait_until='load'); pg.wait_for_timeout(2500)
    pg.evaluate("() => { const b=document.querySelector('#firstVisit [data-fv=\"keep\"]'); if(b)b.click(); const f=document.getElementById('firstVisit'); if(f)f.hidden=true; }")
    pg.evaluate("() => OneulBam.setViewDate('2026-12-12','22:00')")
    pg.wait_for_timeout(400)
    for abbr in ['Dra','UMi','Cep','Ori']:
        pg.evaluate("""(abbr) => { const c=window.SKY_DATA.constellations.find(x=>x.abbr===abbr);
           const h=OneulBam.computeNight(); OneulBam.aimRaDec(c.raH*15, c.decD, c.name); }""", abbr)
        pg.wait_for_timeout(1500)
        pg.evaluate("() => { LiveSky.aimClear(true); LiveSky.setView(null,null,45,0); const t=document.getElementById('toast'); if(t) t.classList.remove('active'); }")
        pg.wait_for_timeout(900)
        pg.evaluate("() => { document.getElementById('liveArtChip').click(); }")  # OFF
        pg.wait_for_timeout(700)
        pg.screenshot(path=str(OUT/('diff_%s_off.png'%abbr)))
        pg.evaluate("() => { document.getElementById('liveArtChip').click(); }")  # ON
        pg.wait_for_timeout(900)
        pg.screenshot(path=str(OUT/('diff_%s_on.png'%abbr)))
        a=Image.open(str(OUT/('diff_%s_off.png'%abbr))).convert('RGB')
        b=Image.open(str(OUT/('diff_%s_on.png'%abbr))).convert('RGB')
        d=ImageChops.difference(a,b).point(lambda v: min(255, v*4))
        d.save(str(OUT/('diff_%s.png'%abbr)))
        print(abbr, 'ok')
    br.close()
srv.shutdown()

import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3143probe'); OUT.mkdir(parents=True, exist_ok=True)
srv, base = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul', user_agent=T.UA, service_workers='block', device_scale_factor=2)
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');localStorage.setItem('bw.deepExt','0');localStorage.setItem('bw.live.conArt','1');}catch(e){}")
    pg = ctx.new_page()
    errs=[]
    pg.on('pageerror', lambda e: errs.append('pageerror: '+str(e)[:200]))
    pg.goto(base+'/mobile.html#live', wait_until='load'); pg.wait_for_timeout(2500)
    pg.evaluate("() => { const b=document.querySelector('#firstVisit [data-fv=\"keep\"]'); if(b)b.click(); const f=document.getElementById('firstVisit'); if(f)f.hidden=true; }")
    pg.evaluate("() => OneulBam.setViewDate('2026-12-12','22:00')")
    pg.evaluate("""() => { const b=document.getElementById('liveArtChip'); if(b && b.getAttribute('aria-pressed')!=='true') b.click(); }""")
    pg.wait_for_timeout(2200)
    print(json.dumps(pg.evaluate("() => Object.fromEntries(['Dra','UMi','Cep','Ori','Cas','Lyr'].map(k=>[k, ConArt.check(k)]))"), ensure_ascii=False, indent=1)[:2000])
    for abbr, name in [('Dra','용자리'),('UMi','작은곰자리'),('Cep','세페우스자리'),('Ori','오리온자리')]:
        pg.evaluate("""(abbr) => { const c = window.SKY_DATA.constellations.find(x=>x.abbr===abbr);
            OneulBam.aimRaDec(c.raH*15, c.decD, c.name); }""", abbr)
        pg.wait_for_timeout(1600)
        pg.evaluate("() => LiveSky.setView(null, null, 30, 0)")
        pg.wait_for_timeout(1400)
        g = pg.evaluate("() => LiveSky.labelGuard()")
        print(abbr, 'art', json.dumps([a for a in g['art'] if a['abbr']==abbr], ensure_ascii=False))
        pg.screenshot(path=str(OUT/('art_%s.png' % abbr)))
    print('errors', errs[:3])
    br.close()
srv.shutdown()

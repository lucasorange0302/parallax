import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390,844), mobile=True)
        pg.evaluate("try{localStorage.setItem('bw.deepExt','0');}catch(e){}")
        pg.wait_for_timeout(800)
        cands = json.loads(pg.evaluate("""()=>{const c=OneulBam.computeNight();const out=[];
          c.planets.forEach(p=>{if(p.hor.alt>12) out.push({kind:'planet',key:p.key,name:p.name,az:p.hor.az,alt:p.hor.alt});});
          if(c.moonHor.alt>12) out.push({kind:'moon',key:'',name:'달',az:c.moonHor.az,alt:c.moonHor.alt});
          return JSON.stringify(out);}"""))
        print('cands', cands)
        t = max(cands, key=lambda x: x['alt'])
        # 10도 옆
        pg.evaluate("(t)=>LiveSky.setView(t.az+10/Math.max(0.3,Math.cos(t.alt*Math.PI/180)), t.alt, 65)", t)
        pg.wait_for_timeout(900)
        print('near:', pg.evaluate("()=>{const c=document.getElementById('liveCenterCard');const b=c.querySelector('.lc-go');return {txt:c.textContent.trim(),hit:c.classList.contains('is-hit'),btn:!!b,h:c.getBoundingClientRect().height}}"))
        pg.screenshot(path='/workspace/screenshots/v3152/_probe_near.png')
        # 클릭
        if pg.query_selector('#liveCenterCard .lc-go'):
            pg.click('#liveCenterCard .lc-go')
            pg.wait_for_timeout(1200)
            print('after click:', pg.evaluate("()=>{const s=LiveSky.state();return {az:Math.round(s.az),alt:Math.round(s.alt),txt:document.getElementById('liveCenterCard').textContent.trim(),hit:document.getElementById('liveCenterCard').classList.contains('is-hit'),toast:document.getElementById('toast').textContent}}"))
            print('target', round(t['az']), round(t['alt']))
        # 아무것도 없는 방향
        pg.evaluate("()=>LiveSky.setView(20, 70, 65)")
        pg.wait_for_timeout(900)
        print('empty:', pg.evaluate("()=>{const c=document.getElementById('liveCenterCard');return {txt:c.textContent.trim(),hit:c.classList.contains('is-hit'),h:c.getBoundingClientRect().height}}"))
        pg.screenshot(path='/workspace/screenshots/v3152/_probe_empty.png')
        print('errs', errs[:2])
        ctx.close(); br.close()
finally:
    srv.shutdown()

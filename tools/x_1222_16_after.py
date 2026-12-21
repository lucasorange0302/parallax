#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT=pathlib.Path('/workspace/screenshots/v3222'); OUT.mkdir(parents=True, exist_ok=True)
res={'tabs':{}, 'sliders':{}, 'sweep':{}}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    try:
        for w in [768, 1024, 1160, 1280]:
            ctx,pg,errs=T.open_page(br, base, 'desktop.html' if w>820 else 'desktop.html', '#catalog', viewport=(w, 800 if w!=768 else 1024), mobile=False)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1000)
            d=json.loads(pg.evaluate("""()=>{const t=document.querySelector('.cat-tabs'); const r=t.getBoundingClientRect();
              const items=[...t.querySelectorAll('.cat-tab')].map(e=>{const b=e.getBoundingClientRect(); return {t:e.innerText.replace(/\\s+/g,' ').trim().slice(0,16), x:Math.round(b.x), w:Math.round(b.width), h:Math.round(b.height), right:Math.round(b.right), y:Math.round(b.y), fs:getComputedStyle(e).fontSize};});
              return JSON.stringify({disp:getComputedStyle(t).display, cols:getComputedStyle(t).gridTemplateColumns, cw:t.clientWidth, sw:t.scrollWidth, right:Math.round(r.right), items, vis:items.filter(i=>i.x>=Math.round(r.x)-1&&i.right<=Math.round(r.right)+1).length, over:Math.max(0,document.documentElement.scrollWidth-innerWidth)}); }"""))
            res['tabs'][str(w)]=d
            print(w, 'display', d['disp'], 'cols', d['cols'], 'sw/cw', d['sw'], d['cw'], 'visible', d['vis'], 'widths', [i['w'] for i in d['items']], 'hs', [i['h'] for i in d['items']], 'over', d['over'])
            if w==768 or w==1024: pg.screenshot(path=str(OUT/f'after_catalog_tabs_{w}.png'))
            ctx.close()
        # mobile live sliders
        ctx,pg,errs=T.open_page(br, base, 'mobile.html', '#live', viewport=(390,844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }")
        pg.wait_for_timeout(700)
        pg.evaluate("()=>{ const r=document.querySelector('#liveAz'); if(r) r.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(300)
        sl=json.loads(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#live .live-field input[type=range], #live .live-grid-range input[type=range]')].map(r=>{const b=r.getBoundingClientRect(); const cs=getComputedStyle(r); const th=cs.getPropertyValue('--x');
          return {id:r.id, w:Math.round(b.width), h:Math.round(b.height), mt:cs.marginTop, bg:cs.backgroundColor};}))"""))
        res['sliders']['390']=sl
        print('390 sliders', sl)
        pg.screenshot(path=str(OUT/f'after_live_controls_390.png'))
        ctx.close()
        ctx,pg,errs=T.open_page(br, base, 'desktop.html', '#live', viewport=(1280,800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        sl2=json.loads(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#live input[type=range]')].filter(r=>r.getBoundingClientRect().width).map(r=>{const b=r.getBoundingClientRect(); return {id:r.id, w:Math.round(b.width), h:Math.round(b.height)};}))"""))
        res['sliders']['1280']=sl2
        print('1280 sliders', sl2)
        ctx.close()
    finally:
        srv.shutdown(); br.close()
(OUT/'measure_after_local.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')

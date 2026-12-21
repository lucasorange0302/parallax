#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT=pathlib.Path('/workspace/screenshots/v3222'); OUT.mkdir(parents=True, exist_ok=True)
TABS_JS="""()=>{const t=document.querySelector('.cat-tabs'); const r=t.getBoundingClientRect();
  const items=[...t.querySelectorAll('.cat-tab')].map(e=>{const b=e.getBoundingClientRect(); return {t:e.innerText.replace(/\\s+/g,' ').trim().slice(0,20), x:Math.round(b.x), w:Math.round(b.width), h:Math.round(b.height), right:Math.round(b.right)};});
  return JSON.stringify({disp:getComputedStyle(t).display, cols:getComputedStyle(t).gridTemplateColumns, cw:t.clientWidth, sw:t.scrollWidth, vis:items.filter(i=>i.x>=Math.round(r.x)-1&&i.right<=Math.round(r.right)+1).length, items, over:Math.max(0,document.documentElement.scrollWidth-innerWidth)}); }"""
SL_JS="""()=>JSON.stringify([...document.querySelectorAll('#live input[type=range]')].filter(r=>{const b=r.getBoundingClientRect(); return b.width>1&&b.height>1&&!r.closest('[hidden]');}).map(r=>{const b=r.getBoundingClientRect(); return {id:r.id, w:Math.round(b.width), h:Math.round(b.height)};}))"""
SITES={'vercel':'https://parallax-kr.vercel.app','pages':'https://lucasorange0302.github.io/parallax'}
res={}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for tag, base in SITES.items():
        res[tag]={}
        for w,h in [(768,1024),(1024,768),(1280,800)]:
            ctx,pg,errs=T.open_page(br, base, 'desktop.html', '#catalog', viewport=(w,h), mobile=False)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1200)
            res[tag]['tabs_%d'%w]=json.loads(pg.evaluate(TABS_JS))
            pg.screenshot(path=str(OUT/(tag+'_catalog_tabs_%d.png'%w)))
            if w==768:
                pg.evaluate("()=>{ document.getElementById('tabQuiz').click(); }")
                pg.wait_for_timeout(700)
                pg.screenshot(path=str(OUT/(tag+'_quiz_768.png')))
            ctx.close()
        ctx,pg,errs=T.open_page(br, base, 'mobile.html', '#live', viewport=(390,844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }")
        pg.wait_for_timeout(700)
        pg.evaluate("()=>{ const r=document.querySelector('#liveAz'); if(r) r.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(300)
        res[tag]['sliders_390']=json.loads(pg.evaluate(SL_JS))
        pg.screenshot(path=str(OUT/(tag+'_live_sliders_390.png')))
        ctx.close()
    br.close()
(OUT/'measure_after.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
for tag in res:
    print(tag, {k:(v.get('disp'), v.get('cols'), v.get('vis'), v.get('over')) for k,v in res[tag].items() if k.startswith('tabs')})
    print(tag, 'sliders', res[tag]['sliders_390'])

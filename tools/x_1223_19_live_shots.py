#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.223 실서버 확인 — 달력 숫자·광량 눈금·검색 지우기 실측 + 스크린샷(Vercel·GitHub Pages)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3223'); OUT.mkdir(parents=True, exist_ok=True)
SITES = {'vercel': 'https://parallax-kr.vercel.app', 'pages': 'https://lucasorange0302.github.io/parallax'}

CAL = """() => { const f = s => { const e = document.querySelector(s); return e ? parseFloat(getComputedStyle(e).fontSize) : null; };
  return JSON.stringify({sc: f('.skc-sc'), pct: f('.skc-pct'), pctTime: f('.skc-pct.is-time'), d: f('.skc-d'), dow: f('.skc-dow span'),
    moon: (()=>{const m=document.querySelector('.skc-moon'); return m?Math.round(m.getBoundingClientRect().width):null;})(),
    cellH: (()=>{const d=document.querySelector('#skcGrid .skc-day'); return d?Math.round(d.getBoundingClientRect().height):null;})(),
    over: Math.max(0, document.documentElement.scrollWidth - innerWidth)}); }"""
TICK = """() => { const ts=[...document.querySelectorAll('.lf-tick')].filter(e=>e.getClientRects().length);
  const box=document.querySelector('.lf-scale-ticks'); return JSON.stringify({n:ts.length, sizes:[...new Set(ts.map(e=>{const r=e.getBoundingClientRect(); return Math.round(r.width)+'x'+Math.round(r.height);}))], boxH: box?Math.round(box.getBoundingClientRect().height):null}); }"""
CLEAR = """() => { const b=document.getElementById('searchClear'); if(!b) return 'null'; const r=b.getBoundingClientRect(); const cx=r.left+r.width/2, cy=r.top+r.height/2;
  const at=(dx,dy)=>{const e=document.elementFromPoint(cx+dx,cy+dy); return e===b||b.contains(e);};
  return JSON.stringify({w:Math.round(r.width), h:Math.round(r.height), hitL:at(-21,0), hitR:at(21,0), hitT:at(0,-21), hitB:at(0,21), miss:at(24,0)}); }"""

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for tag, base in SITES.items():
        res[tag] = {}
        # 달력 390 · 1280
        for w, h, path, mob in [(390, 844, 'mobile.html', True), (1280, 800, 'desktop.html', False)]:
            ctx, pg, errs = T.open_page(br, base, path, '#calendar', viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1500)
            pg.evaluate("()=>{ const g=document.getElementById('skcGrid'); if(g) g.scrollIntoView({block:'start'}); window.scrollBy(0,-70); }")
            pg.wait_for_timeout(400)
            res[tag]['cal_%d' % w] = json.loads(pg.evaluate(CAL))
            pg.screenshot(path=str(OUT / ('%s_calendar_%d.png' % (tag, w))))
            ctx.close()
        # 관측 기록 광량 눈금 390
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        pg.evaluate("()=>{ const t=document.querySelector('.lf-scale-ticks'); if(t) t.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(400)
        res[tag]['ticks_390'] = json.loads(pg.evaluate(TICK))
        pg.screenshot(path=str(OUT / ('%s_plan_ticks_390.png' % tag)))
        ctx.close()
        # 도감 검색 지우기 × 390
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        pg.evaluate("()=>{ const i=document.getElementById('catalogSearch')||document.querySelector('#catalog input[type=search]'); i.value='M42'; i.dispatchEvent(new Event('input',{bubbles:true})); }")
        pg.wait_for_timeout(800)
        pg.evaluate("()=>{ const i=document.getElementById('catalogSearch'); if(i) i.scrollIntoView({block:'center'}); }")
        pg.wait_for_timeout(300)
        res[tag]['clear_390'] = json.loads(pg.evaluate(CLEAR))
        pg.screenshot(path=str(OUT / ('%s_catalog_search_390.png' % tag)))
        ctx.close()
    br.close()
(OUT / 'measure_after.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
for tag in res:
    print(tag, json.dumps(res[tag], ensure_ascii=False)[:700])

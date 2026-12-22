#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.231 수정 뒤 실측 (로컬)."""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3231')
SRV, BASE = T.local_server()
res = {}

def lic_measure(pg):
    return json.loads(pg.evaluate("""() => {
      const x = document.querySelector('#licOverlay .lic-x').getBoundingClientRect();
      const t = document.querySelector('#licOverlay .lic-title'); const tr = t.getBoundingClientRect();
      const range = document.createRange(); range.selectNodeContents(t);
      const runs = [...range.getClientRects()].map(r => [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)]);
      const btns = [...document.querySelectorAll('#licOverlay .lic-toc > button')].map(b => { const q=b.getBoundingClientRect(); return [Math.round(q.width), Math.round(q.height)]; });
      const card = document.querySelector('#licOverlay .lic-card');
      // overlap of runs with x button
      let ov = 0;
      for (const r of runs) { const ox = Math.min(r[2], x.right) - Math.max(r[0], x.left); const oy = Math.min(r[3], x.bottom) - Math.max(r[1], x.top); if (ox>1 && oy>1) ov = Math.max(ov, Math.min(ox,oy)); }
      return JSON.stringify({x:[Math.round(x.left),Math.round(x.top),Math.round(x.right),Math.round(x.bottom)], title:[Math.round(tr.left),Math.round(tr.top),Math.round(tr.right),Math.round(tr.bottom)],
        runs, btnH: [...new Set(btns.map(b=>b[1]))], btnN: btns.length, ov, card:[card.clientWidth, card.scrollWidth], hScroll: card.scrollWidth > card.clientWidth + 1});
    }"""))

def sensor_measure(pg):
    return json.loads(pg.evaluate("""() => {
      const c = document.getElementById('liveSensorChip'); if (!c) return 'null';
      const r = c.getBoundingClientRect(); c.scrollIntoView({block:'center'});
      const rr = c.getBoundingClientRect(); const cx = rr.left + rr.width/2, cy = rr.top + rr.height/2;
      const hit = (dx,dy) => { const e = document.elementFromPoint(cx+dx, cy+dy); return !!e && (e === c || c.contains(e) || e.contains(c)); };
      return JSON.stringify({w: Math.round(r.width), h: Math.round(r.height), hit: {l:hit(-19,0),r:hit(19,0),t:hit(0,-19),b:hit(0,19)}, cls: c.className, pe: getComputedStyle(c).pointerEvents,
        after: (()=>{ const a=getComputedStyle(c,'::after'); return [a.content, a.height, a.position]; })()});
    }"""))

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # license modal at 4 widths
    for w,h,mob in [(360,800,True),(390,844,True),(768,1024,False),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        if mob: pg.evaluate("()=>{ const t=document.getElementById('tabMore'); if(t) t.click(); }")
        else: pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }")
        pg.wait_for_timeout(600)
        pg.evaluate("()=>{ const b=[...document.querySelectorAll('#moreMenu [data-lic-open]')].find(x=>x.offsetParent!==null); if(b) b.click(); }")
        pg.wait_for_timeout(900)
        m = lic_measure(pg)
        res['lic_%d' % w] = m
        print('LIC', w, json.dumps(m, ensure_ascii=False))
        if w == 390: pg.screenshot(path=str(OUT / 'after_license_top_390.png'))
        ctx.close()
    # live sensor chip 390 & 1280
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#live', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        s = sensor_measure(pg)
        res['sensor_%d' % w] = s
        print('SENSOR', w, json.dumps(s, ensure_ascii=False))
        ctx.close()
    # manual lines
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#manual', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    rows = json.loads(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#manual .op-item .op-txt')].map(e => {
      const b=e.querySelector('b'), s=e.querySelector('span'); return {t:(b?b.innerText:'').trim(), d:(s?s.innerText:'').replace(/\\s+/g,' ').trim()}; }))"""))
    want = ['낮·박명에는 밤하늘 기준 안내','별자리 통째로 숨기기','동양 성좌에도 그림']
    got = {r['t']: r['d'] for r in rows}
    for t in want: print('MAN', t, len(got.get(t,'')), got.get(t,'')[:70])
    res['manual'] = {t: [len(got.get(t,'')), got.get(t,'')] for t in want}
    res['manual_total_37'] = sum(len(r['d']) for r in rows)
    res['over'] = pg.evaluate("()=>Math.max(0, document.documentElement.scrollWidth-document.documentElement.clientWidth)")
    ctx.close()
    br.close(); SRV.shutdown()
(OUT / 'after_measure.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('done')

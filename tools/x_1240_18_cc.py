#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.240 — 시각별 관측 지수 띠(.cc-sc) 조작·초점 실측 (로컬)."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
JS = r"""() => {
  const out = {};
  const sc = [...document.querySelectorAll('#cloudChart .cc-sc[data-abs]')];
  out.n = sc.length;
  out.sizes = sc.slice(0,3).map(e => { const r=e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; });
  const picked = document.querySelector('#cloudChart .cc-sc.is-picked');
  out.picked = picked ? picked.getAttribute('data-abs') : null;
  out.pressed = sc.filter(e=>e.getAttribute('aria-pressed')==='true').length;
  out.tab0 = sc.filter(e=>e.getAttribute('tabindex')==='0').length;
  const all = document.getElementById('ccAllNight');
  if (all) { const r=all.getBoundingClientRect(); out.allBtn={txt:all.innerText.trim(), w:Math.round(r.width), h:Math.round(r.height)};
    const cx=r.left+r.width/2, cy=r.top+r.height/2;
    const hit=(dx,dy)=>{ const e=document.elementFromPoint(cx+dx, cy+dy); return !!e && (e===all || all.contains(e)); };
    out.allBtn.hit44 = hit(-19,0)&&hit(19,0)&&hit(0,-19)&&hit(0,19);
    out.allBtn.hit={l:hit(-19,0),r:hit(19,0),t:hit(0,-19),b:hit(0,19)};
  }
  const a = document.activeElement;
  out.active = a ? {tag:a.tagName, cls:String(a.className||'').slice(0,30), abs:a.getAttribute?a.getAttribute('data-abs'):null} : null;
  out.note = (document.querySelector('#cloudChart .cc-score-note')||{}).innerText||'';
  out.viewTime = (document.getElementById('viewDate')||{}).value || '';
  out.hash = location.hash;
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    print('INIT', pg.evaluate(JS), flush=True)
    info = json.loads(pg.evaluate("""()=>{ const sc=[...document.querySelectorAll('#cloudChart .cc-sc[data-abs]')]; if(!sc.length) return 'null';
      const e=sc[Math.min(4, sc.length-1)]; e.scrollIntoView({block:'center', behavior:'instant'}); const r=e.getBoundingClientRect();
      return JSON.stringify({abs:e.getAttribute('data-abs'), x:r.left+r.width/2, y:r.top+r.height/2, w:Math.round(r.width), h:Math.round(r.height)}); }"""))
    print('TARGET', info, flush=True)
    pg.mouse.click(info['x'], info['y']); pg.wait_for_timeout(1600)
    print('AFTER CLICK', pg.evaluate(JS), flush=True)
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(1400)
    print('AFTER RIGHT', pg.evaluate(JS), flush=True)
    pg.keyboard.press('ArrowLeft'); pg.wait_for_timeout(1400)
    print('AFTER LEFT', pg.evaluate(JS), flush=True)
    # all night button click
    b = pg.evaluate("""()=>{ const a=document.getElementById('ccAllNight'); if(!a) return 'null'; a.scrollIntoView({block:'center', behavior:'instant'}); const r=a.getBoundingClientRect(); return JSON.stringify({x:r.left+r.width/2, y:r.top+r.height/2}); }""")
    if b != 'null':
        bj = json.loads(b); pg.mouse.click(bj['x'], bj['y']); pg.wait_for_timeout(1400)
        print('AFTER ALLNIGHT', pg.evaluate(JS), flush=True)
    print('ERRS', errs[:3])
    ctx.close(); br.close(); SRV.shutdown()

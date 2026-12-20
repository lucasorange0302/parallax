#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 실서버 사전 탐색 2 — 무명 링크 · 호버/전환 · 입력 라벨 · 글자 크기."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

JS_NONAME = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '[]';
  const shown = el => { if (el.closest('[hidden]')) return false; const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false; const cs = getComputedStyle(el); return cs.display !== 'none' && cs.visibility !== 'hidden' && +cs.opacity > 0.05; };
  const out=[];
  vis.querySelectorAll('a[href], button, [role=button]').forEach(el=>{
    if(!shown(el)) return;
    const nm=(el.getAttribute('aria-label')||el.innerText||el.getAttribute('title')||'').replace(/\s+/g,' ').trim();
    if(!nm) out.push({tag:el.tagName, cls:(el.className||'').toString().slice(0,40), id:el.id, html:el.outerHTML.replace(/\s+/g,' ').slice(0,160)});
  });
  return JSON.stringify(out);
}"""

JS_LABEL = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '[]';
  const out=[];
  vis.querySelectorAll('input:not([type=hidden]), select, textarea').forEach(el=>{
    if(el.closest('[hidden]')) return;
    const r=el.getBoundingClientRect(); if(r.width<2||r.height<2) return;
    const nm=String(el.getAttribute('aria-label')||el.getAttribute('aria-labelledby')||(el.labels&&el.labels.length?'1':'')||el.getAttribute('title')||el.getAttribute('placeholder')||'').trim();
    if(!nm) out.push({tag:el.tagName, type:el.getAttribute('type'), cls:(el.className||'').toString().slice(0,30), id:el.id});
  });
  return JSON.stringify(out);
}"""

JS_TRANS = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '[]';
  const shown = el => { if (el.closest('[hidden]')) return false; const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false; const cs = getComputedStyle(el); return cs.display !== 'none' && cs.visibility !== 'hidden' && +cs.opacity > 0.05; };
  const agg = {};
  vis.querySelectorAll('button, a[href], [role=button], summary, .chip, .cat-tab, .hour-obj, .target-item, .site-card, .news-card, .obj-card, .con-card, .sa-card, .lu-card, .panel, .lcard, .card').forEach(el=>{
    if(!shown(el)) return;
    const cs=getComputedStyle(el);
    const cls=(el.className||'').toString().trim().split(/\s+/).slice(0,2).join('.') || el.tagName;
    const dur=(cs.transitionDuration||'').split(',')[0].trim();
    const key=cls;
    if(!agg[key]) agg[key]={n:0, dur:dur, prop:cs.transitionProperty.slice(0,40), cur:cs.cursor, hoverBg:null, none:0};
    agg[key].n++;
    if(dur==='0s') agg[key].none++;
  });
  return JSON.stringify(agg);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    noname, nolabel, agg = {}, {}, {}
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(800 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1250)
        for x in json.loads(pg.evaluate(JS_NONAME)):
            k = json.dumps(x, ensure_ascii=False); noname.setdefault(k, []).append(st)
        for x in json.loads(pg.evaluate(JS_LABEL)):
            k = json.dumps(x, ensure_ascii=False); nolabel.setdefault(k, []).append(st)
        for k, v in json.loads(pg.evaluate(JS_TRANS)).items():
            if k not in agg: agg[k] = dict(v, st=[st], none=0)
            agg[k]['n'] += 0
            if v['dur'] == '0s': agg[k]['none'] += v['n']
            agg[k]['n'] += v['n']
            if st not in agg[k]['st']: agg[k]['st'].append(st)
    print('NONAME')
    for k, v in list(noname.items())[:20]: print('  ', v, k[:220])
    print('NOLABEL')
    for k, v in list(nolabel.items())[:20]: print('  ', v, k[:220])
    print('TRANS agg', len(agg))
    rows = sorted(agg.items(), key=lambda kv: -(kv[1]['none'] / max(1, kv[1]['n'])))
    for k, v in rows[:45]:
        print('   %-42s n=%-3d none=%-3d dur=%s cur=%s [%s]' % (k[:42], v['n'], v['none'], v['dur'], v['cur'][:7], ','.join(v['st'][:3])))
    ctx.close()

    # 호버 미리보기 — 대표 조작
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    HOV = r"""(sel) => {
      const el=[...document.querySelectorAll(sel)].filter(e=>!e.closest('[hidden]') && e.getBoundingClientRect().width>2)[0];
      if(!el) return null; const cs=getComputedStyle(el); const r=el.getBoundingClientRect();
      return {bg:cs.backgroundColor, bc:cs.borderColor, col:cs.color, tr:cs.transform, sh:cs.boxShadow.slice(0,30), cx:Math.round(r.left+r.width/2), cy:Math.round(r.top+r.height/2)};
    }"""
    for st, sels in [('today', ['.btn', '.chip', '.summary-card .btn', '.hour-obj', '#btnGeo']), ('catalog', ['.cat-tab', '.chip', '.obj-card']), ('sites', ['.chip', '.site-card']), ('learn', ['.lu-card', '.learn-tab']), ('news', ['.news-card', '.hub-tab'])]:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st); pg.wait_for_timeout(1000)
        for s in sels:
            a = pg.evaluate(HOV, s)
            if not a: print('HOVER', st, s, 'absent'); continue
            pg.mouse.move(a['cx'], a['cy']); pg.wait_for_timeout(350)
            b = pg.evaluate(HOV, s)
            ch = [k for k in ('bg', 'bc', 'col', 'tr', 'sh') if a[k] != b[k]]
            print('HOVER', st, s, 'changes:', ch, 'dur:', pg.evaluate("(s)=>{const el=[...document.querySelectorAll(s)].filter(e=>!e.closest('[hidden]')&&e.getBoundingClientRect().width>2)[0]; return el?getComputedStyle(el).transitionDuration:'-';}", s))
            pg.mouse.move(5, 500); pg.wait_for_timeout(150)
    ctx.close()
    br.close()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.206 실서버 접근성·구조 실측 — 중복 id · 이름 없는 조작 · 제목 단계 · 탭 화살표 · 초점 테두리."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
STRUCT = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '{}';
  const ids = {}; document.querySelectorAll('[id]').forEach(e => { ids[e.id] = (ids[e.id]||0)+1; });
  const dupIds = Object.entries(ids).filter(x => x[1] > 1).map(x => x[0]);
  const noName = [];
  const nameOf = el => (el.getAttribute('aria-label') || el.innerText || el.getAttribute('title') || el.getAttribute('alt') || '').trim();
  vis.querySelectorAll('button, a[href], input:not([type=hidden]), select, textarea, [role=button], [tabindex]').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    if (!nameOf(el) && el.type !== 'checkbox' && el.type !== 'radio') {
      // checkbox/radio may be labeled via <label>
      const lab = el.id ? document.querySelector('label[for="' + el.id + '"]') : (el.closest('label'));
      if (!(lab && (lab.innerText || '').trim())) noName.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,30), type: el.type || ''});
    }
  });
  const hs = [...vis.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(h => !h.closest('[hidden]') && h.getBoundingClientRect().height > 4).map(h => ({t: h.tagName, x: (h.innerText||'').trim().slice(0,24)}));
  let badOrder = [];
  for (let i = 1; i < hs.length; i++) { if (+hs[i].t[1] > +hs[i-1].t[1] + 1) badOrder.push(hs[i-1].t + '→' + hs[i].t + ' ' + hs[i].x); }
  const imgsNoAlt = [...vis.querySelectorAll('img')].filter(i => !i.hasAttribute('alt') && !i.closest('[hidden]') && i.getBoundingClientRect().width > 4).map(i => (i.getAttribute('src')||'').slice(0,50));
  const tabs = [...vis.querySelectorAll('.hub-tab')].length ? [...document.querySelectorAll('.hub-tabs .hub-tab')].map(t => ({id: t.id, ti: t.getAttribute('tabindex'), sel: t.getAttribute('aria-selected'), vis: t.getClientRects().length > 0})) : [];
  return JSON.stringify({dupIds, noName: noName.slice(0,8), hs: hs.slice(0,8), badOrder: badOrder.slice(0,5), imgsNoAlt: imgsNoAlt.slice(0,5), tabs});
}"""
res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1600)
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(600)
        res[st] = json.loads(pg.evaluate(STRUCT))
    # hub tab arrow keys test
    pg.evaluate("()=>{ location.hash='#learn'; window.scrollTo(0,0); }"); pg.wait_for_timeout(600)
    pg.evaluate("()=>{ document.querySelector('#hubTab-learn').focus(); }")
    seq = []
    for k in ['ArrowRight','ArrowRight','ArrowLeft','End','Home']:
        pg.keyboard.press(k); pg.wait_for_timeout(120)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.id||a.tagName)+' '+(a.innerText||'').trim().slice(0,12);}")])
    res['_hub_arrows'] = seq
    # focus-visible test: press Tab on today, inspect active outline
    pg.evaluate("()=>{ location.hash='#today'; window.scrollTo(0,0); document.activeElement && document.activeElement.blur && document.activeElement.blur(); }"); pg.wait_for_timeout(500)
    pg.keyboard.press('Tab'); pg.wait_for_timeout(150)
    fr = []
    for _ in range(5):
        fr.append(pg.evaluate("()=>{const a=document.activeElement; const cs=getComputedStyle(a); return {id:a.id||a.className.toString().slice(0,20)||a.tagName, o: cs.outlineStyle+' '+cs.outlineWidth+' '+cs.outlineColor, sh: cs.boxShadow.slice(0,30)};}"))
        pg.keyboard.press('Tab'); pg.wait_for_timeout(120)
    res['_focus_tab'] = fr
    ctx.close(); br.close()
pathlib.Path('/workspace/tmp/v3207/a11y_3206.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
for st,v in res.items():
    if st.startswith('_'): continue
    flags = {k:v[k] for k in ('dupIds','noName','badOrder','imgsNoAlt') if v[k]}
    if flags or (v['tabs'] and any(t['ti'] is None for t in v['tabs'])):
        print('==', st, json.dumps({**flags, 'tabs': [(t['id'],t['ti'],t['sel']) for t in v['tabs']][:5]}, ensure_ascii=False)[:350])
print('arrows:', res['_hub_arrows']); print('focus:', res['_focus_tab'])

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.222 before 실측 탐침 2 — 작은 글씨 요소 목록, 작은 터치 표적 상세(부모 label 포함), live 칩·버튼 실측."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'

FONTS_DETAIL = """(thr) => {
  const out=[]; const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden);
  for (const el of document.querySelectorAll('section[data-view] *')) {
    if (!vis.some(v=>v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    const t=(el.innerText||'').trim(); if (!t || el.children.length) continue;
    const cs=getComputedStyle(el); if (cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0) continue;
    const fs=parseFloat(cs.fontSize); if (fs>0 && fs<thr) out.push({fs:Math.round(fs*10)/10, cls:(el.className||el.id||'').toString().slice(0,36), tag:el.tagName.toLowerCase(), t:t.replace(/\\s+/g,' ').slice(0,24)});
  }
  // summarize by cls+fs
  const m={}; for (const x of out) { const k=x.fs+'|'+x.tag+'|'+x.cls; m[k]=m[k]||{n:0, ex:x.t}; m[k].n++; }
  return JSON.stringify({total:out.length, groups:Object.entries(m).sort((a,b)=>b[1].n-a[1].n).slice(0,30).map(([k,v])=>({k,...v}))});
}"""

TARGETS = """() => {
  const out=[]; const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden);
  const sel='a[href], button, input, select, textarea, [role="button"], [onclick], summary';
  for (const el of document.querySelectorAll(sel)) {
    if (!vis.some(v=>v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    const r=el.getBoundingClientRect(); if (r.width<1||r.height<1) continue;
    const cs=getComputedStyle(el); if (cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0) continue;
    if (el.tagName==='INPUT' && el.type==='checkbox') {
      const lab = el.closest('label') || (el.id && document.querySelector('label[for="'+el.id+'"]'));
      const lr = lab ? lab.getBoundingClientRect() : null;
      if (lr && lr.height>=40 && lr.width>=40) continue;
      out.push({tag:'input[checkbox]', id:el.id||'', cls:(el.className||'').toString().slice(0,30), txt:(lab?lab.innerText:'').replace(/\\s+/g,' ').trim().slice(0,24), w:Math.round(r.width), h:Math.round(r.height), lab: lr?Math.round(lr.width)+'x'+Math.round(lr.height):null, checked:el.checked});
      continue;
    }
    if (r.height < 42 || r.width < 42) out.push({tag:el.tagName.toLowerCase(), id:el.id||'', cls:(el.className||'').toString().slice(0,36), txt:(el.innerText||el.getAttribute('aria-label')||'').replace(/\\s+/g,' ').trim().slice(0,26), w:Math.round(r.width), h:Math.round(r.height)});
  }
  return JSON.stringify(out);
}"""

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    for st in ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky', 'learn', 'guide', 'science', 'records', 'manual', 'lab', 'mypage']:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(800 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 1050)
        if st == 'live':
            pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }")
            pg.wait_for_timeout(500)
        res.setdefault('fonts', {})[st] = json.loads(pg.evaluate(FONTS_DETAIL, 11))
        res.setdefault('targets', {})[st] = json.loads(pg.evaluate(TARGETS))
    ctx.close()
    br.close()
pathlib.Path('/workspace/tools-out/probe_1223_19_2.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('=== FONTS <11px (390)')
for st, v in res['fonts'].items():
    if v['total']:
        print(' ', st, v['total'], '|', ' ; '.join('%s x%d "%s"' % (g['k'], g['n'], g['ex'][:16]) for g in v['groups'][:8]))
print('=== SMALL TARGETS 390 (checkbox label >=40x40 제외)')
for st, v in res['targets'].items():
    if v:
        print(' ', st, len(v))
        seen={}
        for x in v:
            k=x['tag']+'#'+x['id']+'.'+x['cls'][:20]+' '+str(x['w'])+'x'+str(x['h'])
            seen.setdefault(k, [0, x['txt']]); seen[k][0]+=1
        for k,(n,t) in seen.items(): print('     x%d %s "%s"' % (n,k,t[:18]))

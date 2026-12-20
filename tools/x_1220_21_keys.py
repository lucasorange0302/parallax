#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.214 사전 탐침 2 — Tab 초점 표시(실제 Tab 키) · 토글 상태 · 대화상자 · 메뉴/공유/기능찾기."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3214'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
J = lambda x: json.loads(x) if isinstance(x, str) else x
report = {'base': BASE, 'tag': TAG}

FOCUS = r"""() => {
  const a = document.activeElement; if (!a || a === document.body) return JSON.stringify(null);
  const cs = getComputedStyle(a); const r = a.getBoundingClientRect();
  const out = {tag:a.tagName, id:a.id||'', cls:(a.className||'').toString().slice(0,30), t:(a.innerText||a.getAttribute('aria-label')||a.placeholder||'').trim().slice(0,20),
    fv: a.matches(':focus-visible'), ow: cs.outlineWidth, os: cs.outlineStyle, oc: cs.outlineColor, bs: cs.boxShadow, bc: cs.borderColor, bg: cs.backgroundColor,
    vis: r.width>=1 && r.height>=1};
  return JSON.stringify(out);
}"""

TOGGLES = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; if (!vis) return '[]';
  const out = [];
  vis.querySelectorAll('button, [role=button], [role=tab]').forEach(b => {
    if (b.closest('[hidden]')) return; const r = b.getBoundingClientRect(); if (r.width<4||r.height<4) return;
    const cs = getComputedStyle(b); if (cs.visibility==='hidden'||cs.display==='none') return;
    const on = b.classList.contains('is-on') || b.classList.contains('is-active') || b.classList.contains('active') || b.classList.contains('is-on2') || b.getAttribute('aria-pressed')==='true' || b.getAttribute('aria-current') || b.getAttribute('aria-expanded')==='true';
    const hasState = b.hasAttribute('aria-pressed') || b.hasAttribute('aria-expanded') || b.hasAttribute('aria-selected') || b.hasAttribute('aria-current');
    if (on && !hasState) out.push('ON-NOSTATE ' + b.tagName + '.' + (b.className||'').toString().slice(0,26) + ' :: ' + (b.innerText||'').trim().slice(0,18));
    if (b.hasAttribute('aria-pressed')) {
      const p = b.getAttribute('aria-pressed') === 'true';
      const cls = b.classList.contains('is-on') || b.classList.contains('is-active') || b.classList.contains('active') || b.classList.contains('on');
      if (p !== cls) out.push('MISMATCH aria-pressed=' + p + ' classOn=' + cls + ' .' + (b.className||'').toString().slice(0,26) + ' :: ' + (b.innerText||'').trim().slice(0,18));
    }
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, path in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        tog = {}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
            pg.wait_for_timeout(700 if st not in ('live','skymap','sites','spacearchive','news','board') else 1150)
            t = J(pg.evaluate(TOGGLES))
            if t: tog[st] = t
        report['toggles_%d' % w] = tog
        print('TOGGLES', w, json.dumps(tog, ensure_ascii=False)[:1200], flush=True)
        # Tab pass on key screens
        focus = {}
        for st in ['today','catalog','calendar','sites','plan','learn','guide','records','notices','lab','mypage','board','mysky']:
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
            pg.wait_for_timeout(750 if st not in ('live','skymap','sites','spacearchive','news','board') else 1200)
            pg.evaluate("()=>{ try{document.activeElement.blur();}catch(e){} }")
            pg.evaluate("()=>{ const m=document.getElementById('mainContent'); if(m) m.focus(); }")
            seen = []
            for i in range(70):
                pg.keyboard.press('Tab')
                pg.wait_for_timeout(18)
                f = J(pg.evaluate(FOCUS))
                if not f: continue
                key = (f['tag'], f['id'], f['cls'], f['t'])
                if any(x['key'] == list(key) for x in seen): continue
                vis_ring = (f['os'] != 'none' and float(f['ow'].replace('px','')) >= 1)
                ring = vis_ring or (f['bs'] not in ('none', ''))
                seen.append({'key': list(key), 'ring': ring, 'fv': f['fv'], 'ow': f['ow'], 'bs': f['bs'][:40], 'bc': f['bc'], 'vis': f['vis']})
            nor = [s for s in seen if not s['ring']]
            focus[st] = {'n': len(seen), 'noring': nor[:12], 'nnoring': len(nor)}
            print('TAB', w, st, 'n', len(seen), 'noring', len(nor), json.dumps(nor[:6], ensure_ascii=False)[:500], flush=True)
        report['focus_%d' % w] = focus
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
(OUT / ('%s_keys_probe.json' % TAG)).write_text(json.dumps(report, ensure_ascii=True, indent=1), encoding='utf-8')
print('DONE keys')

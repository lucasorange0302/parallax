#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.214 사전 탐침 5 — 고정폭 숫자(tabular-nums)·reduced-motion 애니메이션·th scope·영역 이름·호버 전환."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3214'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
J = lambda x: json.loads(x) if isinstance(x, str) else x

NUM = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; if (!vis) return '{}';
  const out = {num: [], th: [], anonSec: [], hover0: []};
  const shown = e => { const r=e.getBoundingClientRect(); if (r.width<4||r.height<4) return false; const cs=getComputedStyle(e); return cs.display!=='none'&&cs.visibility!=='hidden'&&!e.closest('[hidden]'); };
  const numericCtx = 'td, .skc-day, .skc-date, .skc-score, .kb-score, .site-score, .sc-score, .obj-mag, .md-stat strong, .hd-val, .hour-temp, .row-val, .sat-row td, .data-table td, .result-count, .kb-temp, .day-temp';
  vis.querySelectorAll(numericCtx).forEach(e => {
    if (!shown(e)) return;
    const t = (e.innerText||'').trim(); if (!/\d/.test(t)) return;
    const cs = getComputedStyle(e);
    if (!/tabular-nums/.test(cs.fontVariantNumeric)) out.num.push({cls:(e.className||e.tagName).toString().slice(0,22), t:t.replace(/\s+/g,' ').slice(0,16), fv:cs.fontVariantNumeric});
  });
  vis.querySelectorAll('th').forEach(e => { if (shown(e)) out.th.push({t:(e.innerText||'').trim().slice(0,10), scope:e.getAttribute('scope')||''}); });
  out.anonSec = {id: vis.id, name: vis.getAttribute('aria-label')||vis.getAttribute('aria-labelledby')||'', role: vis.getAttribute('role')||''};
  vis.querySelectorAll('button, a[href], summary, [role=button], .chip, .cat-tab, .mini-btn').forEach(e => {
    if (!shown(e)) return; const cs = getComputedStyle(e);
    if (cs.transitionDuration === '0s' || parseFloat(cs.transitionDuration || '0') === 0) out.hover0.push({tag:e.tagName, cls:(e.className||'').toString().slice(0,24), t:(e.innerText||'').trim().slice(0,14)});
  });
  return JSON.stringify(out);
}"""

ANIM = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; if (!vis) return '[]';
  const out = [];
  document.querySelectorAll('*').forEach(e => {
    if (e.closest('[hidden]')) return; const cs = getComputedStyle(e);
    if (cs.animationName && cs.animationName !== 'none' && cs.animationPlayState === 'running' && parseFloat(cs.animationDuration) > 0.01) out.push({tag:e.tagName, cls:(e.className||'').toString().slice(0,24), an:cs.animationName, d:cs.animationDuration, inf:cs.animationIterationCount});
  });
  return JSON.stringify(out);
}"""

rep = {'base': BASE}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # numeric & th & hover transitions 390 + 1280
    for w, h, mob, path in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        agg = {'num': {}, 'th': {}, 'hover0': {}, 'anon': {}}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
            pg.wait_for_timeout(700 if st not in ('live','skymap','sites','spacearchive','news','board') else 1150)
            d = J(pg.evaluate(NUM))
            for x in d['num']:
                k = x['cls'] + ' :: ' + (x['t'][:10] if False else '')
                agg['num'].setdefault(x['cls'], {'n': 0, 'ex': x['t'], 'st': set()}); agg['num'][x['cls']]['n'] += 1; agg['num'][x['cls']]['st'].add(st)
            for x in d['th']:
                agg['th'].setdefault(x['t'], x['scope'])
            for x in d['hover0']:
                k = x['tag'] + '.' + x['cls']
                agg['hover0'].setdefault(k, {'n': 0, 'ex': x['t'], 'st': set()}); agg['hover0'][k]['n'] += 1; agg['hover0'][k]['st'].add(st)
            agg['anon'][st] = d['anonSec']
        print('== NUM %d — normal %d kinds' % (w, len(agg['num'])), flush=True)
        for k, v in list(agg['num'].items())[:20]: print('   ', k, v['n'], sorted(v['st'])[:3], '::', v['ex'], flush=True)
        print('== TH %d' % w, json.dumps(agg['th'], ensure_ascii=False), flush=True)
        print('== HOVER0 %d — kinds %d' % (w, len(agg['hover0'])), flush=True)
        for k, v in list(agg['hover0'].items())[:25]: print('   ', k, v['n'], sorted(v['st'])[:3], '::', v['ex'], flush=True)
        print('== SECNAME sample', json.dumps({k:agg['anon'][k] for k in ('today','calendar','notices')}, ensure_ascii=False), flush=True)
        rep['num_%d' % w] = {k: dict(v, st=sorted(v['st'])) for k, v in agg['num'].items()}
        rep['hover0_%d' % w] = {k: dict(v, st=sorted(v['st'])) for k, v in agg['hover0'].items()}
        rep['th_%d' % w] = agg['th']
        rep['sec_%d' % w] = agg['anon']
        ctx.close()
    # reduced motion
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR', timezone_id='Asia/Seoul', reduced_motion='reduce', service_workers='block')
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); localStorage.setItem('bw.deepExt','0'); } catch (e) {}")
    pg = ctx.new_page(); pg.goto(BASE + '/mobile.html#today', wait_until='domcontentloaded'); pg.wait_for_timeout(1900)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    rm = {}
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
        pg.wait_for_timeout(750 if st not in ('live','skymap','sites','spacearchive','news','board') else 1200)
        a = J(pg.evaluate(ANIM))
        if a: rm[st] = a
        # also check transition durations
    print('== REDUCED-MOTION running animations', json.dumps(rm, ensure_ascii=False)[:1500], flush=True)
    rep['reduced'] = rm
    ctx.close(); br.close()
if SRV: SRV.shutdown()
(OUT / ('%s_num.json' % TAG)).write_text(json.dumps(rep, ensure_ascii=True, indent=1), encoding='utf-8')
print('DONE num')

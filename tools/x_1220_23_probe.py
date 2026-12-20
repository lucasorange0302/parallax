#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.215 사전 탐침 1 — 실서버(v3.214) 20화면 × 390·1280: 이름 없는 조작 요소 · img alt · 입력 이름 ·
탭 aria-current · 상태 ARIA · 긴 안내 문구 · 대화상자 속성."""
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
OUT = pathlib.Path('/workspace/screenshots/v3215'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
J = lambda x: json.loads(x) if isinstance(x, str) else x

PROBE = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  const out = {noname: [], imgnoalt: [], inputnoname: [], longcopy: [], curtab: [], statecls: [], aria: {}, h: []};
  const shown = e => { if (!e || e.closest('[hidden]')) return false; const r = e.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return false; const cs = getComputedStyle(e); return cs.visibility !== 'hidden' && cs.display !== 'none' && cs.opacity !== '0'; };
  // 문서 전체 기준 탭 바
  const tb = document.getElementById('tabBar');
  if (tb) out.curtab = [...tb.querySelectorAll('a,button,[role=tab]')].map(b => ({t:(b.innerText||'').trim().slice(0,10), cls:(b.className||'').toString().slice(0,30), cur:b.getAttribute('aria-current'), sel:b.getAttribute('aria-selected'), aria:(b.getAttribute('aria-label')||''), tag:b.tagName}));
  // 화면 랜드마크 머리
  const sec = vis;
  if (sec) { out.aria = {label: sec.getAttribute('aria-label'), labelledby: sec.getAttribute('aria-labelledby'), role: sec.getAttribute('role')}; }
  if (!vis) return JSON.stringify(out);
  const nameOf = e => { let n = (e.getAttribute('aria-label') || '').trim(); if (n) return n;
    const lb = e.getAttribute('aria-labelledby'); if (lb) { n = lb.split(/\s+/).map(id => (document.getElementById(id)||{}).innerText || '').join(' ').trim(); if (n) return n; }
    n = (e.innerText || '').trim(); if (n) return n; n = (e.getAttribute('title') || '').trim(); if (n) return n;
    const im = e.querySelector('img[alt]'); if (im && im.alt.trim()) return im.alt.trim();
    const ttl = e.querySelector('[title]'); if (ttl) return ttl.getAttribute('title');
    return ''; };
  vis.querySelectorAll('button, a[href], [role=button], [role=tab], summary, select, input:not([type=hidden]), textarea').forEach(e => {
    if (!shown(e)) return;
    if (e.closest('svg')) return;
    const nm = nameOf(e);
    if (!nm) out.noname.push({tag: e.tagName, id: e.id, cls: (e.className||'').toString().slice(0,30), type: e.getAttribute('type') || ''});
    if (e.matches('input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=range]), select, textarea')) {
      let labeled = false;
      if (e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || e.getAttribute('title') || e.getAttribute('placeholder')) labeled = true;
      if (e.id && document.querySelector('label[for="' + e.id + '"]')) labeled = true;
      if (e.closest('label')) labeled = true;
      if (!labeled) out.inputnoname.push({tag: e.tagName, id: e.id, cls:(e.className||'').toString().slice(0,30), type: e.getAttribute('type') || ''});
    }
  });
  vis.querySelectorAll('img').forEach(im => { if (!shown(im)) return; if (!im.hasAttribute('alt')) out.imgnoalt.push((im.getAttribute('src')||'').slice(0,60)); });
  // 상태 클래스는 있는데 aria 상태가 없는 토글/탭
  vis.querySelectorAll('button, [role=tab], [role=button], a').forEach(b => {
    if (!shown(b)) return; const cls = (b.className||'').toString();
    const on = /(^|\s)(is-active|is-on|is-open|active|selected|is-current)(\s|$)/.test(cls) && /(tab|chip|pill|seg|btn|nav|select|opt)/i.test(cls);
    const has = b.hasAttribute('aria-pressed') || b.hasAttribute('aria-expanded') || b.hasAttribute('aria-selected') || b.hasAttribute('aria-current');
    if (on && !has) out.statecls.push({tag:b.tagName, cls:cls.slice(0,34), t:(b.innerText||'').trim().slice(0,16)});
  });
  // 긴 안내 문구 (보이는 p/li/note/lead 중 100자 이상)
  vis.querySelectorAll('p, li, .lead, .hint, .note, small').forEach(e => {
    if (!shown(e) || e.children.length > 2) return;
    const t = (e.innerText||'').replace(/\s+/g,' ').trim(); if (t.length >= 100 && !e.closest('dialog, .modal, [role=dialog]'))
      out.longcopy.push({cls:(e.className||'').toString().slice(0,26), len:t.length, t:t.slice(0,160)});
  });
  // 대화상자
  document.querySelectorAll('dialog, [role=dialog], [aria-modal]').forEach(d => {
    out.h.push({id:d.id, role:d.getAttribute('role'), modal:d.getAttribute('aria-modal'), lb:d.getAttribute('aria-labelledby'), al:d.getAttribute('aria-label'), open:d.hasAttribute('open') || d.tagName==='DIALOG'});
  });
  return JSON.stringify(out);
}"""

rep = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, path in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        agg = {'noname': [], 'imgnoalt': [], 'inputnoname': [], 'longcopy': [], 'statecls': [], 'curtab': None, 'aria': {}}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
            pg.wait_for_timeout(700 if st not in ('live','skymap','sites','spacearchive','news','board') else 1150)
            d = J(pg.evaluate(PROBE))
            if not agg['curtab']: agg['curtab'] = d['curtab']
            for k in ('noname', 'imgnoalt', 'inputnoname', 'statecls'):
                for x in d[k]:
                    if not any(x == y for y in agg[k]): agg[k].append({**x, 'st': st} if isinstance(x, dict) else x)
            for x in d['longcopy']:
                agg['longcopy'].append({**x, 'st': st})
            agg['aria'][st] = d['aria']
        rep[str(w)] = agg
        print('=== %d ===' % w, flush=True)
        print('NONAME', len(agg['noname']), json.dumps(agg['noname'][:20], ensure_ascii=False), flush=True)
        print('IMGNOALT', len(agg['imgnoalt']), agg['imgnoalt'][:5], flush=True)
        print('INPUTNONAME', len(agg['inputnoname']), json.dumps(agg['inputnoname'][:20], ensure_ascii=False), flush=True)
        print('STATECLS', len(agg['statecls']), json.dumps(agg['statecls'][:14], ensure_ascii=False), flush=True)
        print('CURTAB', json.dumps(agg['curtab'], ensure_ascii=False)[:600], flush=True)
        print('ARIA', json.dumps({k:v for k,v in list(agg['aria'].items())[:6]}, ensure_ascii=False), flush=True)
        print('LONGCOPY', len(agg['longcopy']), flush=True)
        for x in sorted(agg['longcopy'], key=lambda x: -x['len'])[:40]:
            print('   %d [%s] .%s :: %s' % (x['len'], x['st'], x['cls'], x['t'][:120]), flush=True)
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
(OUT / ('%s_probe.json' % TAG)).write_text(json.dumps(rep, ensure_ascii=True, indent=1), encoding='utf-8')
print('DONE probe')

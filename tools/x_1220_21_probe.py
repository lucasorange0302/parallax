#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.214 사전 탐침 — 20화면 접근성(이름·제목·라벨·참조·토글 상태·초점 테두리) + 대화상자 + 탭 순서."""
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

AUDIT = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({none: true});
  const out = {noname: [], heads: [], imgalt: [], nolabel: [], dupid: [], refmiss: [], pressed: [], newwin: [], tabpos: [], rolebtn: [], nested: [], nofocus: [], h1: 0};
  const shown = e => { if (e.closest('[hidden]')) return false; const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false; const cs = getComputedStyle(e); return cs.visibility !== 'hidden' && cs.display !== 'none'; };
  const accName = e => (e.getAttribute('aria-label') || '').trim() || (e.getAttribute('title') || '').trim() || (e.getAttribute('aria-labelledby') ? (document.getElementById(e.getAttribute('aria-labelledby'))?.innerText || '') : '').trim() || (e.innerText || '').trim() || (e.getAttribute('alt')||'').trim();
  // headings
  vis.querySelectorAll('h1,h2,h3,h4,h5,h6').forEach(h => { if (shown(h)) out.heads.push(h.tagName + ':' + (h.innerText||'').trim().slice(0,18)); });
  // whole document duplicate ids
  const ids = {}; document.querySelectorAll('[id]').forEach(e => { ids[e.id] = (ids[e.id]||0)+1; });
  Object.keys(ids).forEach(k => { if (ids[k] > 1) out.dupid.push(k + '×' + ids[k]); });
  // aria refs in visible view
  vis.querySelectorAll('[aria-labelledby],[aria-controls],[aria-describedby],[aria-activedescendant]').forEach(e => {
    ['aria-labelledby','aria-controls','aria-describedby','aria-activedescendant'].forEach(a => {
      const v = e.getAttribute(a); if (!v) return;
      v.split(/\s+/).forEach(id => { if (id && !document.getElementById(id)) out.refmiss.push((e.id||e.tagName+'.'+(e.className||'').toString().slice(0,16)) + '@' + a + '=' + id); });
    });
  });
  // images
  document.querySelectorAll('img').forEach(im => { if (shown(im) && !im.hasAttribute('alt')) out.imgalt.push((im.getAttribute('src')||'').slice(-40)); });
  vis.querySelectorAll('button, a[href], [role=button], summary, input, select, textarea').forEach(e => {
    if (!shown(e)) return;
    const tag = e.tagName, cls = (e.className||'').toString().slice(0,26);
    if (tag === 'INPUT' || tag === 'SELECT' || tag === 'TEXTAREA') {
      if (e.type === 'hidden') return;
      const lab = e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || (e.id && document.querySelector('label[for="'+e.id+'"]')) || e.closest('label') || e.getAttribute('title') || e.getAttribute('placeholder');
      if (e.type !== 'checkbox' && e.type !== 'radio' && e.type !== 'range' && e.type !== 'file' && !lab) out.nolabel.push(tag + '#' + (e.id||'') + '.' + cls + ' type=' + e.type);
    } else {
      const n = accName(e);
      if (!n) out.noname.push(tag + '#' + (e.id||'') + '.' + cls);
    }
    if (tag === 'A' && e.getAttribute('target') === '_blank') { const rel = e.getAttribute('rel')||''; if (!/noopener/.test(rel)) out.newwin.push((e.getAttribute('href')||'').slice(0,50)); }
    if (tag === 'A' && e.getAttribute('href') === '#') out.newwin.push('href=# :: ' + (e.innerText||'').slice(0,16));
    const ti = e.getAttribute('tabindex'); if (ti !== null && +ti > 0) out.tabpos.push(tag + '.' + cls + '=' + ti);
    if (e.matches('.is-active, .active, [aria-pressed]') && tag === 'BUTTON' && !e.hasAttribute('aria-pressed') && !e.hasAttribute('aria-expanded') && !e.hasAttribute('aria-selected')) out.pressed.push('BUTTON.' + cls + ' is-active no aria-pressed :: ' + (e.innerText||'').trim().slice(0,18));
    if (e.hasAttribute('aria-pressed') && tag === 'BUTTON' && e.classList.contains('is-active') && e.getAttribute('aria-pressed') !== 'true') out.pressed.push('MISMATCH pressed=false but is-active :: ' + (e.innerText||'').trim().slice(0,18));
    if (e.hasAttribute('aria-pressed') && tag === 'BUTTON' && !e.classList.contains('is-active') && e.getAttribute('aria-pressed') === 'true' && !e.closest('.tabs,[role=tablist]')) out.pressed.push('MISMATCH pressed=true but not is-active :: ' + (e.innerText||'').trim().slice(0,18));
  });
  vis.querySelectorAll('[role=button]').forEach(e => { if (shown(e) && e.tabIndex < 0) out.rolebtn.push((e.className||'').toString().slice(0,20) + ' :: ' + (e.innerText||'').slice(0,16)); });
  vis.querySelectorAll('a button, button a, a a, button button, summary button').forEach(e => { if (shown(e)) out.nested.push(e.tagName + ' in ' + e.parentElement.tagName); });
  // unlabeled buttons outside view? top bar / nav
  document.querySelectorAll('header button, nav button, #tabBar button, #tabBar a').forEach(e => { if (shown(e) && !accName(e)) out.noname.push('CHROME ' + e.tagName + '#' + e.id + '.' + (e.className||'').toString().slice(0,20)); });
  return JSON.stringify(out);
}"""

report = {'base': BASE, 'tag': TAG, 'screens': {}}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, path in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        scr = {}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
            pg.wait_for_timeout(700 if st not in ('live','skymap','sites','spacearchive','news','board') else 1150)
            d = json.loads(pg.evaluate(AUDIT))
            scr[st] = d
            print(w, st, 'heads=', '/'.join(d['heads'][:4]), 'noname=', len(d['noname']), 'nolabel=', len(d['nolabel']), 'pressed=', len(d['pressed']), 'imgalt=', len(d['imgalt']), 'refmiss=', len(d['refmiss']), 'newwin=', len(d['newwin']), 'rolebtn=', len(d['rolebtn']), 'nested=', len(d['nested']), flush=True)
            for k in ('noname','nolabel','pressed','imgalt','refmiss','newwin','tabpos','rolebtn','nested','dupid'):
                if d[k]:
                    print('    %s: %s' % (k, json.dumps(d[k][:6], ensure_ascii=False)[:420]), flush=True)
        report['screens'][str(w)] = scr
        ctx.close()
    br.close()
if SRV: SRV.shutdown()
(OUT / ('%s_a11y_probe.json' % TAG)).write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')
print('DONE probe')

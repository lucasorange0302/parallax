#!/usr/bin/env python3
import json, pathlib, sys, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
PROBE = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = {heads: [], nameless: [], unlabeled: [], dupIds: [], alt: [], exp: []};
  const ids = {};
  document.querySelectorAll('[id]').forEach(e => { ids[e.id] = (ids[e.id]||0)+1; });
  out.dupIds = Object.entries(ids).filter(([,n]) => n > 1).map(([k]) => k);
  vis.forEach(v => {
    v.querySelectorAll('h1,h2,h3,h4,h5,h6').forEach(h => {
      const r = h.getBoundingClientRect(); if (r.width < 2) return;
      out.heads.push({t: h.tagName, txt: (h.innerText||'').replace(/\s+/g,' ').trim().slice(0,26)});
    });
    v.querySelectorAll('button, a, [role=button], [role=tab], input, select, textarea').forEach(e => {
      if (e.closest('[hidden]')) return;
      const r = e.getBoundingClientRect(); if (r.width < 6 || r.height < 6) return;
      const cs = getComputedStyle(e); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
      const nm = (e.getAttribute('aria-label') || e.innerText || e.getAttribute('title') || e.getAttribute('placeholder') || '').replace(/\s+/g,' ').trim();
      if (!nm) out.nameless.push({tag: e.tagName, cls: (e.className||'').toString().slice(0,40), id: e.id, html: e.outerHTML.slice(0,120)});
      if ((e.tagName === 'INPUT' || e.tagName === 'SELECT' || e.tagName === 'TEXTAREA') && !e.getAttribute('aria-label') && !e.labels?.length && !e.getAttribute('placeholder')) {
        out.unlabeled.push({tag: e.tagName, id: e.id, cls: (e.className||'').toString().slice(0,40), type: e.type});
      }
    });
    v.querySelectorAll('img').forEach(im => {
      const r = im.getBoundingClientRect(); if (r.width < 8 || r.height < 8) return;
      if (!im.hasAttribute('alt')) out.alt.push((im.getAttribute('src')||'').slice(0,60));
    });
    v.querySelectorAll('[aria-expanded],[aria-pressed],[aria-checked]').forEach(e => {
      out.exp.push({tag: e.tagName, cls: (e.className||'').toString().slice(0,30), exp: e.getAttribute('aria-expanded'), pr: e.getAttribute('aria-pressed'), ch: e.getAttribute('aria-checked')});
    });
  });
  out.headseq = out.heads.map(h => h.t.charAt(1)).join('');
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st); pg.wait_for_timeout(700)
        d = json.loads(pg.evaluate(PROBE))
        print('==', st, 'heads', d['headseq'], '| nameless', len(d['nameless']), '| unlabeled', len(d['unlabeled']), '| dupIds', d['dupIds'][:5], '| imgNoAlt', len(d['alt']))
        for x in d['nameless'][:6]: print('   N', x)
        for x in d['unlabeled'][:4]: print('   U', x)
        for x in d['alt'][:3]: print('   A', x)
    ctx.close(); br.close(); srv.shutdown()

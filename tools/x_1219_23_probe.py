#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.203 실서버 — 23시 회차 후보 발굴: 접근성 이름 · alt · 제목 위계 · focus 눈금 · 새 창 링크."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'before'
if MODE == 'before':
    BASE = 'https://parallax-kr.vercel.app'; srv = None
else:
    srv, BASE = T.local_server()

OUT = pathlib.Path('/workspace/tmp/v3204_probe'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

NAMES = r"""() => {
  const out = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(out);
  vis.querySelectorAll('button, a[href], [role=button], summary, input, select, textarea, [tabindex]').forEach(e => {
    if (e.closest('[hidden]') || e.closest('svg')) return;
    const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const txt = (e.innerText || e.textContent || '').trim();
    const aria = e.getAttribute('aria-label') || '';
    const lab = e.getAttribute('aria-labelledby');
    const title = e.getAttribute('title') || '';
    const alt = (e.querySelector('img[alt]') || {}).alt || '';
    const ph = e.getAttribute('placeholder') || '';
    const type = e.getAttribute('type') || '';
    let name = txt || aria || (lab ? document.getElementById(lab)?.textContent : '') || alt || title || ph;
    if (!name && (type === 'checkbox' || type === 'radio' || type === 'range') ) name = '(no name)';
    if (!name) out.push({tag: e.tagName, cls: (e.className || '').toString().slice(0, 40), id: e.id || '',
      html: e.outerHTML.slice(0, 140).replace(/\s+/g, ' ')});
  });
  return JSON.stringify(out);
}"""

ALTS = r"""() => {
  const out = [];
  document.querySelectorAll('img').forEach(im => {
    if (im.closest('[hidden]')) return;
    const r = im.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    if (!im.hasAttribute('alt')) out.push({src: (im.getAttribute('src') || '').slice(0, 70), cls: (im.className || '').slice(0, 30)});
  });
  return JSON.stringify(out);
}"""

HEAD = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = [];
  vis.querySelectorAll('h1,h2,h3,h4,h5,h6').forEach(h => {
    if (h.closest('[hidden]')) return;
    const r = h.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(h); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    out.push({lvl: +h.tagName[1], cls: (h.className || '').toString().slice(0, 30), t: h.innerText.replace(/\s+/g, ' ').trim().slice(0, 34)});
  });
  return JSON.stringify(out);
}"""

BLANK = r"""() => {
  const out = [];
  document.querySelectorAll('a[target=_blank]').forEach(a => {
    if (a.closest('[hidden]')) return;
    const rel = (a.getAttribute('rel') || '');
    if (!/noopener|noreferrer/.test(rel)) out.push({href: (a.getAttribute('href') || '').slice(0, 70), rel, t: a.innerText.trim().slice(0, 24)});
  });
  return JSON.stringify(out);
}"""

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1900)
        names = {}; alts = {}; blank = {}; heads = {}
        for st in STATES:
            errs.clear()
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(800 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1300)
            n = json.loads(pg.evaluate(NAMES))
            if n: names[st] = n
            a = json.loads(pg.evaluate(ALTS))
            if a: alts[st] = a
            b = json.loads(pg.evaluate(BLANK))
            if b: blank[st] = b
            hd = json.loads(pg.evaluate(HEAD))
            heads[st] = hd
        res[str(w)] = {'names': names, 'alts': alts, 'blank': blank, 'heads': heads}
        print('=== %d ===' % w, flush=True)
        for k, v in names.items(): print(' NAME', k, len(v), json.dumps(v[:4], ensure_ascii=False)[:600], flush=True)
        for k, v in alts.items(): print(' ALT', k, len(v), json.dumps(v[:4], ensure_ascii=False)[:400], flush=True)
        for k, v in blank.items(): print(' BLANK', k, len(v), json.dumps(v[:3], ensure_ascii=False)[:400], flush=True)
        for k, v in heads.items():
            lv = [x['lvl'] for x in v]
            # find jumps (e.g. h2 -> h4)
            jumps = [(v[i]['lvl'], v[i+1]['lvl'], v[i]['t'], v[i+1]['t']) for i in range(len(v)-1) if v[i+1]['lvl'] - v[i]['lvl'] > 1]
            if jumps: print(' HEADJUMP', k, json.dumps(jumps[:4], ensure_ascii=False)[:400], flush=True)
        ctx.close()
    br.close()
if srv: srv.shutdown()
(OUT / ('probe_%s.json' % MODE)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE', OUT / ('probe_%s.json' % MODE))

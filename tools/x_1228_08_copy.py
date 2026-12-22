#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  for (const v of vis) {
    for (const el of v.querySelectorAll('p, .panel-note, .section-sub, .eyebrow, small, .hint, .note')) {
      if (el.closest('[hidden]')) continue;
      const t = (el.innerText || '').trim().replace(/\s+/g, ' ');
      if (t.length < 22) continue;
      const cs = getComputedStyle(el);
      if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) continue;
      const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
      const cls = String(el.className || el.tagName).slice(0, 30);
      out.push({cls, id: el.id, len: t.length, t: t.slice(0, 150)});
    }
  }
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, 'https://parallax-kr.vercel.app', 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(750 if st not in ('live','skymap','sites','spacearchive','news','catalog','learn') else 1000)
        r = json.loads(pg.evaluate(JS))
        print('==', st, len(r))
        for x in r:
            print('  %3d %-22s %-12s %s' % (x['len'], x['cls'], x['id'], x['t'][:110]))
    ctx.close(); br.close()

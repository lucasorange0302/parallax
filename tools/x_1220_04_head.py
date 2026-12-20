#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = 'https://parallax-kr.vercel.app'
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '';
  const out = [];
  vis.querySelectorAll('h1, h2, .hero-title, .view-title, .screen-title').forEach(h => {
    if (h.closest('[hidden]')) return;
    const r = h.getBoundingClientRect(); if (r.width < 5) return;
    const cs = getComputedStyle(h);
    const range = document.createRange(); range.selectNodeContents(h);
    const rects = [...range.getClientRects()].filter(x => x.width > 2 && x.height > 2);
    const lines = [];
    for (const x of rects) {
      const L = lines.find(l => Math.abs(l.top - Math.round(x.top)) <= 6);
      if (L) { L.left = Math.min(L.left, x.left); L.right = Math.max(L.right, x.right); L.top = Math.min(L.top, x.top); }
      else lines.push({top: Math.round(x.top), left: x.left, right: x.right});
    }
    if (lines.length) {
      lines.forEach(l => l.w = l.right - l.left);
      const last = lines[lines.length - 1].w, maxw = Math.max(...lines.map(l => l.w));
      out.push({tag: h.tagName, cls: (h.className || '').toString().slice(0, 24), t: (h.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 40), n: lines.length, lastRatio: Math.round(last / maxw * 100), lw: Math.round(last), maxw: Math.round(maxw), fs: cs.fontSize, tw: cs.textWrap || cs.textWrapStyle || '', wb: cs.wordBreak});
    }
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(360,800,True),(390,844,True)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        print('===', w)
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s; window.scrollTo(0,0);}", st)
            pg.wait_for_timeout(550)
            d = json.loads(pg.evaluate(JS))
            for x in d:
                if x['n'] > 1:
                    print('%-11s %s.%s fs %s n%d last %d%% (%d/%d) tw=%s wb=%s :: %s' % (st, x['tag'], x['cls'], x['fs'], x['n'], x['lastRatio'], x['lw'], x['maxw'], x['tw'], x['wb'], x['t']))
        ctx.close()
    br.close()

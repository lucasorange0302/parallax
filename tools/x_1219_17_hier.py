#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 17시 — 화면 제목(H2)·소개문 타이포그래피 일관성."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(null);
  const hs = [...vis.querySelectorAll('h1,h2,h3')].filter(e => e.getBoundingClientRect().width > 1 && !e.closest('[hidden]'));
  const pick = hs.map(e => { const cs = getComputedStyle(e); const r = e.getBoundingClientRect();
    return {tag: e.tagName, cls: (e.className || '').toString().slice(0, 26), fs: parseFloat(cs.fontSize), fw: cs.fontWeight,
      lh: cs.lineHeight, mt: cs.marginTop, mb: cs.marginBottom, t: e.innerText.trim().replace(/\s+/g, ' ').slice(0, 40)}; });
  // 리드 문단: 제목 다음에 오는 첫 p
  let lead = null;
  const sec = hs.length ? hs[0].parentElement : null;
  if (sec) { const p = sec.querySelector(':scope > p, :scope > div > p'); if (p) { const cs = getComputedStyle(p);
    lead = {fs: parseFloat(cs.fontSize), color: cs.color, lh: cs.lineHeight, mb: cs.marginBottom, t: p.innerText.trim().slice(0, 30)}; } }
  return JSON.stringify({pick, lead});
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1300)
            d = json.loads(pg.evaluate(JS))
            if not d: continue
            first = d['pick'][:2]
            print('%-13s' % st, ' | '.join('%s %s %.1f/%s lh%s mt%s mb%s [%s]' % (x['tag'], x['fw'], x['fs'], round(float(x['fw'])), x['lh'], x['mt'], x['mb'], x['t'][:22]) for x in first),
                  '|| lead', json.dumps(d['lead'], ensure_ascii=False)[:110])
        ctx.close()
    br.close()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 실서버 — 구조 점검: 겹친 id · 이모지만 있는 조작 · 새 창 링크 rel · 그림 크기 · 가로 스크롤 목록."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

J = r"""() => {
  const out = {dupIds: {}, emojiOnly: [], blank: [], noDims: 0, scrollers: []};
  const ids = {}; document.querySelectorAll('[id]').forEach(e => { ids[e.id] = (ids[e.id] || 0) + 1; });
  for (const k in ids) if (ids[k] > 1) out.dupIds[k] = ids[k];
  document.querySelectorAll('button, a[href], [role=button]').forEach(e => {
    if (e.closest('[hidden]')) return;
    const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const t = (e.innerText || '').trim();
    const name = t || e.getAttribute('aria-label') || e.getAttribute('title') || '';
    // emoji-only: has no Hangul/Latin letters and no aria-label/title
    if (t && !/[가-힣A-Za-z0-9]/.test(t) && !e.getAttribute('aria-label') && !e.getAttribute('title'))
      out.emojiOnly.push({tag: e.tagName, id: e.id || '', cls: (e.className || '').toString().slice(0, 30), t});
  });
  document.querySelectorAll('a[target=_blank]').forEach(a => { if (!/noopener|noreferrer/.test(a.rel || '')) out.blank.push((a.getAttribute('href') || '').slice(0, 50)); });
  // horizontal scrollers in visible section: clipped content?
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (vis) vis.querySelectorAll('*').forEach(e => {
    const cs = getComputedStyle(e);
    if ((cs.overflowX === 'auto' || cs.overflowX === 'scroll') && e.scrollWidth > e.clientWidth + 4 && e.clientWidth > 40) {
      out.scrollers.push({cls: (e.className || e.tagName).toString().slice(0, 30), cw: e.clientWidth, sw: e.scrollWidth,
        hbar: e.offsetHeight - e.clientHeight, t: (e.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 30)});
    }
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        print('#####', w)
        for st in ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky', 'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'lab', 'manual', 'mypage']:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(750 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1250)
            d = json.loads(pg.evaluate(J))
            if d['dupIds'] or d['emojiOnly'] or d['blank'] or d['scrollers']:
                print('===', st)
                if d['dupIds']: print('  dupIds', d['dupIds'])
                if d['emojiOnly']: print('  emojiOnly', json.dumps(d['emojiOnly'], ensure_ascii=False)[:400])
                if d['blank']: print('  blank', d['blank'][:5])
                if d['scrollers']: print('  scrollers', json.dumps(d['scrollers'], ensure_ascii=False)[:400])
        ctx.close()
    br.close()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""글자 겹침·잘림 전수 — 20화면 × 5폭. 겹친 글자 상자와 잘린 글자를 찾습니다."""
import sys, json
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
DEV = [(360, 800, True), (390, 844, True), (1280, 800, False)]

JS = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  if (!sec) return '{}';
  sec.querySelectorAll('[data-ov]').forEach(e => e.removeAttribute('data-ov'));
  const boxes = [];
  const walker = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT, null);
  let n, i = 0;
  while ((n = walker.nextNode())) {
    const t = (n.nodeValue || '').replace(/\s+/g, ' ').trim();
    if (t.length < 2) continue;
    const el = n.parentElement; if (!el) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 6 || r.height < 6) continue;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity < .05) continue;
    if (r.bottom < 0) continue;
    el.setAttribute('data-ov', i);
    boxes.push({i: i++, t: t.slice(0, 26), cls: (el.className || el.tagName).toString().slice(0, 34),
      x: r.x, y: r.y, w: r.width, h: r.height, inline: s.display === 'inline'});
  }
  const hits = [];
  for (let a = 0; a < boxes.length; a++) {
    for (let b = a + 1; b < boxes.length; b++) {
      const A = boxes[a], B = boxes[b];
      if (B.y > A.y + A.h) break;
      const ea = document.querySelector('[data-ov="' + A.i + '"]'), eb = document.querySelector('[data-ov="' + B.i + '"]');
      if (ea && eb && (ea.contains(eb) || eb.contains(ea))) continue;
      const ox = Math.min(A.x + A.w, B.x + B.w) - Math.max(A.x, B.x);
      const oy = Math.min(A.y + A.h, B.y + B.h) - Math.max(A.y, B.y);
      if (ox > 4 && oy > 4) {
        const ar = ox * oy;
        if (ar > Math.min(A.w * A.h, B.w * B.h) * 0.12) hits.push([A.cls + ':' + A.t, B.cls + ':' + B.t, Math.round(ox), Math.round(oy)]);
      }
    }
  }
  // 잘린 글자: overflow hidden 인데 scrollHeight/Width 가 더 큰 것
  const clipped = [];
  sec.querySelectorAll('*').forEach(el => {
    const s = getComputedStyle(el);
    if (!/hidden|clip/.test(s.overflow + s.overflowX + s.overflowY)) return;
    if (!el.textContent || el.textContent.trim().length < 2) return;
    if (el.closest('svg')) return;
    const r = el.getBoundingClientRect();
    if (r.width < 20 || r.height < 8) return;
    const dx = el.scrollWidth - el.clientWidth, dy = el.scrollHeight - el.clientHeight;
    if (dx > 2 || dy > 3) clipped.push({cls: (el.className || el.tagName).toString().slice(0, 34), dx, dy, t: el.textContent.replace(/\s+/g, ' ').trim().slice(0, 30), ell: s.textOverflow});
  });
  return JSON.stringify({hits: hits.slice(0, 10), clipped: clipped.slice(0, 10)});
}"""

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    total = 0
    for (w, h, mob) in DEV:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1000)
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(520)
            d = json.loads(pg.evaluate(JS))
            if d.get('hits') or d.get('clipped'):
                print('\n[%d %s] 겹침 %d · 잘림 %d' % (w, st, len(d['hits']), len(d['clipped'])))
                for x in d['hits'][:6]: print('   겹침', x)
                for x in d['clipped'][:3]: print('   잘림', x)
                total += 1
        ctx.close()
    br.close()
print('\n문제 화면:', total)

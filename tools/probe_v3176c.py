#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""위치 줄·라벨 텍스트와 잘림 실측"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
JS = r"""() => {
  const out = { labels: [], selects: [], hero: [] };
  document.querySelectorAll('#today label, #today .field-label').forEach(l => {
    const r = l.getBoundingClientRect();
    if (r.width < 1) return;
    out.labels.push({ t: l.textContent.trim().slice(0, 30), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width) });
  });
  document.querySelectorAll('#today select').forEach(s => {
    const r = s.getBoundingClientRect(); const cs = getComputedStyle(s);
    out.selects.push({ t: s.value, sel: (s.selectedOptions[0] || {}).textContent, x: Math.round(r.x), y: Math.round(r.y),
      w: Math.round(r.width), h: Math.round(r.height), fs: cs.fontSize, pad: cs.paddingRight, ellipsis: cs.textOverflow,
      sw: s.scrollWidth, cw: s.clientWidth });
  });
  const card = document.querySelector('#today .hero-card, #today .moon-hero, #today [class*="hero"]');
  if (card) {
    const r = card.getBoundingClientRect();
    out.hero.push({ cls: card.className, t: card.textContent.replace(/\s+/g, ' ').trim().slice(0, 160), y: Math.round(r.y), h: Math.round(r.height) });
  }
  /* 위치 줄의 모든 글자 */
  const loc = document.querySelector('#today .loc-row, #today .today-loc, #today [class*="loc"]');
  if (loc) out.locText = loc.textContent.replace(/\s+/g, ' ').trim().slice(0, 120);
  const all = document.getElementById('today');
  out.todayText = all ? all.innerText.replace(/\n+/g, ' | ').slice(0, 700) : '';
  return JSON.stringify(out);
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h) in [(390, 844), (360, 800), (1280, 800)]:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=w < 700)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                pg.wait_for_timeout(2000)
                r = json.loads(pg.evaluate(JS))
                print('=== %dx%d' % (w, h))
                print(' labels', json.dumps(r['labels'], ensure_ascii=False))
                print(' selects', json.dumps(r['selects'], ensure_ascii=False))
                print(' hero', json.dumps(r['hero'], ensure_ascii=False)[:400])
                print(' loc', r.get('locText'))
                print(' text', r['todayText'][:600])
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()

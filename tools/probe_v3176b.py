#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.176 후보 실측 — .btn-primary 대비 · 시각 띠 칩 크기/누름 · 다이얼 눈금 글자"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
JS = r"""() => {
  const out = { prim: [], chips: [], dial: [] };
  document.querySelectorAll('.btn-primary').forEach(b => {
    if (!b.offsetParent && getComputedStyle(b).position !== 'fixed') return;
    const cs = getComputedStyle(b), r = b.getBoundingClientRect();
    if (r.width < 2) return;
    out.prim.push({ t: b.textContent.trim().slice(0, 22), color: cs.color, bg: cs.backgroundColor, bi: cs.backgroundImage.slice(0, 70),
                    fs: cs.fontSize, fw: cs.fontWeight, w: Math.round(r.width), h: Math.round(r.height) });
  });
  document.querySelectorAll('.cc-sc').forEach(c => {
    const r = c.getBoundingClientRect();
    out.chips.push({ t: c.textContent.trim(), cls: c.className, w: +r.width.toFixed(1), h: +r.height.toFixed(1),
                     x: Math.round(r.x), y: Math.round(r.y), tag: c.tagName, aria: c.getAttribute('aria-label') });
  });
  document.querySelectorAll('#live .tm-dial, .tm-scale, .tm-dial-val').forEach(d => {
    const r = d.getBoundingClientRect();
    out.dial.push({ cls: d.className, w: Math.round(r.width), h: Math.round(r.height), vis: r.width > 0 && r.height > 0 });
  });
  return JSON.stringify(out);
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob, v) in [(390, 844, True, 'today'), (360, 800, True, 'today'), (1280, 800, False, 'today'), (1280, 800, False, 'live')]:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#' + v, viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                pg.wait_for_timeout(2200)
                r = json.loads(pg.evaluate(JS))
                print('=== [%dx%d] #%s' % (w, h, v))
                print('  primary buttons:', json.dumps(r['prim'][:6], ensure_ascii=False))
                ch = r['chips']
                print('  chips %d' % len(ch))
                if ch:
                    print('  first %s' % json.dumps(ch[0], ensure_ascii=False))
                    print('  gap %s' % [round(ch[i + 1]['x'] - (ch[i]['x'] + ch[i]['w']), 1) if i + 1 < len(ch) else None for i in range(len(ch))])
                print('  dial:', json.dumps(r['dial'][:4], ensure_ascii=False))
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()

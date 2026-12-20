#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""탐색 — 데스크톱(포인터)에서 '누를 수 있는 카드'가 마우스를 올렸을 때 반응하는지 실측.

  사용: python3 tools/x_1218v184_hover.py [base]
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != '-' else '').rstrip('/')
STATES = ['today', 'catalog', 'calendar', 'sites', 'board', 'mysky', 'learn', 'news',
          'notices', 'records', 'plan', 'glossary', 'spacearchive', 'mypage', 'lab']

COLLECT = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  const out = [];
  const seen = new Set();
  document.querySelectorAll('[data-hp]').forEach(e => e.removeAttribute('data-hp'));
  const cand = sec.querySelectorAll('a[href], button, [role="button"], [tabindex="0"], .obj-card, .dd-card, .bd-post, .nt-row, .news-card, .sat-card');
  cand.forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 80 || r.height < 28) return;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none' || s.pointerEvents === 'none') return;
    const cls = (el.className || '').toString().split(' ').slice(0, 2).join('.');
    const key = cls + '|' + Math.round(r.width) + 'x' + Math.round(r.height);
    if (seen.has(key)) return;
    seen.add(key);
    el.setAttribute('data-hp', out.length);
    out.push({i: out.length, tag: el.tagName, cls: cls.slice(0, 40),
      t: (el.innerText || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 26),
      w: Math.round(r.width), h: Math.round(r.height)});
  });
  return JSON.stringify(out.slice(0, 26));
}"""

SNAP = r"""i => {
  const el = document.querySelector('[data-hp="' + i + '"]');
  if (!el) return null;
  const s = getComputedStyle(el);
  return JSON.stringify({bg: s.backgroundColor, bc: s.borderTopColor, bw: s.borderTopWidth,
    sh: s.boxShadow, tf: s.transform, c: s.color, fi: s.filter, op: s.opacity, td: s.textDecorationLine});
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 900), mobile=False)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        total = 0
        flat = 0
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            items = json.loads(pg.evaluate(COLLECT))
            rows = []
            for it in items:
                before = json.loads(pg.evaluate(SNAP, it['i']))
                if before is None:
                    continue
                pg.hover('[data-hp="%d"]' % it['i'], force=True)
                pg.wait_for_timeout(160)
                after = json.loads(pg.evaluate(SNAP, it['i']))
                pg.mouse.move(3, 3)
                pg.wait_for_timeout(60)
                diff = {k: (before[k], after[k]) for k in before if before[k] != after[k]}
                total += 1
                if not diff:
                    flat += 1
                rows.append({'cls': it['cls'], 't': it['t'], 'size': '%dx%d' % (it['w'], it['h']),
                             'changed': list(diff.keys())})
            print('\n=== %s — 반응 없음 %d/%d' % (st, sum(1 for r in rows if not r['changed']), len(rows)))
            for r in rows:
                if not r['changed']:
                    print('   FLAT', json.dumps(r, ensure_ascii=False))
        print('\n총 %d · 반응 없음 %d' % (total, flat))
        print('errs', errs[:2])
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()

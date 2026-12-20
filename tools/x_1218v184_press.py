#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""탐색 — 폰 화면(390)에서 '누르는 동안' 반응이 없는 조작을 찾습니다.

  누르는 동안(:active) transform·opacity·background·border 가 하나도 바뀌지 않는 요소를 모읍니다.
  누르고 있던 손가락은 요소 밖으로 옮긴 뒤 떼서 클릭이 일어나지 않게 합니다.

  사용: python3 tools/x_1218v184_press.py [base] [width]
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != '-' else '').rstrip('/')
W = int(sys.argv[2] if len(sys.argv) > 2 else 390)
STATES = ['today', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky', 'learn', 'guide',
          'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'mypage']

COLLECT = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  document.querySelectorAll('[data-pr]').forEach(e => e.removeAttribute('data-pr'));
  const out = [], seen = {};
  const sel = 'a[href], button, [role="button"], summary, [tabindex="0"]';
  sec.querySelectorAll(sel).forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 60 || r.height < 22) return;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none' || s.pointerEvents === 'none') return;
    if (el.closest('.tabbar')) return;                 /* 하단 탭바는 따로 봅니다 */
    const cls = (el.className || el.tagName).toString().split(' ').filter(c => c && c !== 'is-active' && !c.startsWith('is-')).slice(0, 2).join('.');
    const key = cls + '|' + Math.round(r.width / 8) + 'x' + Math.round(r.height / 8) + '|' + (el.textContent || '').replace(/\s+/g, '').slice(0, 8);
    if (seen[key]) return;
    seen[key] = 1;
    el.setAttribute('data-pr', out.length);
    out.push({i: out.length, cls: cls.slice(0, 34), tag: el.tagName,
      t: (el.innerText || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 24),
      w: Math.round(r.width), h: Math.round(r.height)});
  });
  return JSON.stringify(out.slice(0, 40));
}"""

AT = r"""i => {
  const el = document.querySelector('[data-pr="' + i + '"]');
  if (!el) return null;
  el.scrollIntoView({block: 'center'});
  const r = el.getBoundingClientRect();
  if (r.top < 0 || r.bottom > innerHeight) return null;
  return JSON.stringify({x: r.x + Math.min(r.width / 2, 140), y: r.y + Math.min(r.height / 2, 20)});
}"""

SNAP = r"""i => {
  const el = document.querySelector('[data-pr="' + i + '"]');
  if (!el) return null;
  const s = getComputedStyle(el);
  return JSON.stringify({tf: s.transform, op: s.opacity, bg: s.backgroundColor, bc: s.borderTopColor, c: s.color, sh: s.boxShadow});
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(W, 900), mobile=True)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        tot = flat = 0
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(800)
            items = json.loads(pg.evaluate(COLLECT))
            rows = []
            for it in items:
                pos = pg.evaluate(AT, it['i'])
                if not pos:
                    continue
                pos = json.loads(pos)
                pg.wait_for_timeout(60)
                b = pg.evaluate(SNAP, it['i'])
                if b is None:
                    continue
                b = json.loads(b)
                try:
                    pg.mouse.move(pos['x'], pos['y'])
                    pg.mouse.down()
                    pg.wait_for_timeout(170)
                    a = json.loads(pg.evaluate(SNAP, it['i']) or 'null')
                    pg.mouse.move(2, 2)
                    pg.mouse.up()
                    pg.wait_for_timeout(60)
                except Exception as e:
                    pg.mouse.up()
                    continue
                if a is None:
                    continue
                diff = [k for k in b if b[k] != a[k]]
                tot += 1
                if not diff:
                    flat += 1
                rows.append({'cls': it['cls'], 't': it['t'], 'size': '%dx%d' % (it['w'], it['h']), 'ch': diff})
            print('\n=== %s — 반응 없음 %d/%d' % (st, sum(1 for r in rows if not r['ch']), len(rows)))
            for r in rows:
                if not r['ch']:
                    print('   FLAT', json.dumps(r, ensure_ascii=False))
        print('\n총 %d · 반응 없음 %d' % (tot, flat))
        print('errs', errs[:2])
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()

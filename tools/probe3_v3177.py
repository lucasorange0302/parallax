#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.177 탐색 4 — 여러 날짜의 「가장 좋은 관측 시간」이 어떻게 적히는지"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
DATES = sys.argv[2].split(',') if len(sys.argv) > 2 else ['2026-12-17', '2026-12-18', '2026-12-19',
                                                          '2026-12-20', '2026-12-21', '2026-12-22',
                                                          '2026-12-23', '2026-12-24', '2026-12-25', '2026-12-26']

REC = r"""() => {
  const rec = document.querySelector('.cc-recommend');
  const cells = [...document.querySelectorAll('.cc-sc')].map(e => ({ a: e.getAttribute('data-abs'), v: e.textContent.trim(),
    b: e.classList.contains('is-best') }));
  return JSON.stringify({ rec: rec ? rec.textContent.replace(/\s+/g, ' ').trim() : null, cells: cells });
}
"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
        pg.wait_for_timeout(1500)
        for d in DATES:
            pg.evaluate("(d) => OneulBam.setViewDate(d, '')", d)
            pg.wait_for_timeout(1400)
            r = json.loads(pg.evaluate(REC))
            best = [c['a'] for c in r['cells'] if c['b']]
            scores = ' '.join('%s:%s' % (c['a'], c['v']) for c in r['cells'])
            print(d, '|', r['rec'])
            print('    best', best)
            print('    ', scores)
        print('errs', errs[:3])
        ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 02시 — 시·도별 시·군·구/명소 옵션 글자 폭 실측(선택 상자 안에서 잘리는 옵션)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

PROBE = r"""(prov) => {
  const s = document.getElementById('provinceSelect');
  const d = document.getElementById('districtSelect');
  s.value = prov; s.dispatchEvent(new Event('change'));
  const cs = getComputedStyle(d);
  const r = d.getBoundingClientRect();
  const c = document.createElement('canvas').getContext('2d');
  c.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
  const pad = parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight);
  const avail = r.width - pad - 30;
  const opts = [...d.options].map(o => ({ t: o.textContent, w: Math.round(c.measureText(o.textContent).width) }));
  opts.sort((a, b) => b.w - a.w);
  return JSON.stringify({ avail: Math.round(avail), n: opts.length, worst: opts.slice(0, 2),
    cut: opts.filter(o => o.w > avail + 1.5).length });
}"""


def run():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h) in [(360, 800), (390, 844)]:
                ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(w, h), mobile=True)
                pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                            "document.querySelectorAll('.first-visit-wrap').forEach(e=>e.style.display='none');"
                            "}catch(e){}")
                pg.wait_for_timeout(1600)
                ids = pg.evaluate("() => [...document.querySelectorAll('#provinceSelect option')].map(o => o.value)")
                print('\n== %dx%d — 시·도 %d개 ==' % (w, h, len(ids)))
                for pid in ids:
                    d = json.loads(pg.evaluate(PROBE, pid))
                    print('  %-10s avail %3d · 옵션 %2d · 잘림 %2d · 최장 %s' % (
                        pid, d['avail'], d['n'], d['cut'],
                        ' / '.join('%s(%d)' % (o['t'][:22], o['w']) for o in d['worst'])))
                print('errs', errs[:3])
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    run()

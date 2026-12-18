#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 02시 — 데스크톱(768·1024·1280) 선택 상자 폭과 최장 옵션."""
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
  const cs = getComputedStyle(d), r = d.getBoundingClientRect();
  const c = document.createElement('canvas').getContext('2d');
  c.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
  const pad = parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight);
  const avail = r.width - pad - 30;
  const opts = [...d.options].map(o => ({ t: o.textContent, w: Math.round(c.measureText(o.textContent).width) }));
  opts.sort((a, b) => b.w - a.w);
  const ps = getComputedStyle(s), pr = s.getBoundingClientRect();
  return JSON.stringify({ distW: Math.round(r.width), avail: Math.round(avail), n: opts.length,
    cut: opts.filter(o => o.w > avail + 1.5).length, worst: opts[0],
    provW: Math.round(pr.width), provAvail: Math.round(pr.width - parseFloat(ps.paddingLeft) - parseFloat(ps.paddingRight) - 30) });
}"""


def run():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h) in [(768, 1024), (1024, 768), (1280, 800)]:
                ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(w, h), mobile=False)
                pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                            "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                            "}catch(e){}")
                pg.wait_for_timeout(1600)
                print('\n== %dx%d ==' % (w, h))
                for pid in ['p:seoul', 'p:gyeonggi', 'spots']:
                    print('  ', pid, pg.evaluate(PROBE, pid))
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    run()

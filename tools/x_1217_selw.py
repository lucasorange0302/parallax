#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 02시 — 입력칸·선택 상자의 글자 폭 실측(옵션 최대 포함)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

PROBE = r"""(sel) => {
  const el = document.querySelector(sel);
  if (!el) return JSON.stringify({ missing: sel });
  const cs = getComputedStyle(el);
  const r = el.getBoundingClientRect();
  const c = document.createElement('canvas').getContext('2d');
  c.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
  const ls = parseFloat(cs.letterSpacing) || 0;
  const m = t => Math.round(c.measureText(t).width + ls * t.length);
  const pad = parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight);
  const avail = Math.round(r.width - pad - (el.tagName === 'SELECT' ? 30 : 2));
  const cur = el.tagName === 'SELECT' ? (el.selectedOptions[0] || {}).textContent : (el.value || el.placeholder);
  let worst = null;
  if (el.tagName === 'SELECT') {
    [...el.options].forEach(o => { const w = m(o.textContent); if (!worst || w > worst.w) worst = { t: o.textContent, w: w }; });
  }
  return JSON.stringify({ sel: sel, tag: el.tagName, w: Math.round(r.width), avail: avail, ls: ls,
    cur: (cur || '').trim(), curW: m((cur || '').trim()), worst: worst });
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
                            "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                            "}catch(e){}")
                pg.wait_for_timeout(1600)
                for sel in ['#provinceSelect', '#districtSelect']:
                    print(w, pg.evaluate(PROBE, sel))
                pg.evaluate("() => { const s=document.getElementById('provinceSelect'); s.value='spots'; s.dispatchEvent(new Event('change')); }")
                pg.wait_for_timeout(600)
                print(w, pg.evaluate(PROBE, '#districtSelect'))
                for v, sel in [('mysky', '.msSearch'), ('learn', '.luSearch'), ('catalog', '.catSearch'), ('glossary', '.glSearch')]:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(800)
                    print(w, v, pg.evaluate(PROBE, sel))
                print('errs', errs[:3])
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    run()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 02시 — 후보 문구 폭 실측(mysky 검색칸·학습관 검색칸·시·도 옵션)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

M = r"""(arg) => {
  const sel = arg[0], texts = arg[1];
  const el = document.querySelector(sel);
  if (!el) return JSON.stringify({ missing: sel });
  const cs = getComputedStyle(el);
  const r = el.getBoundingClientRect();
  const c = document.createElement('canvas').getContext('2d');
  c.font = (cs.fontStyle||'normal') + ' ' + cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
  const ls = parseFloat(cs.letterSpacing) || 0;
  const pad = parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight);
  return JSON.stringify({ sel: sel, w: Math.round(r.width), pad: Math.round(pad),
    avail: Math.round(r.width - pad), out: texts.map(t => ({ t: t, w: Math.round(c.measureText(t).width + ls * t.length) })) });
}"""


def run():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for w, h in [(360, 800), (390, 844), (402, 874)]:
                ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mysky', viewport=(w, h), mobile=True)
                pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                            "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                            "}catch(e){}")
                pg.wait_for_timeout(1500)
                print('\n== %dx%d ==' % (w, h))
                print(' mysky', pg.evaluate(M, ['#msSearch', ["관측 대상 · 촬영지 · 제목으로 찾기", "촬영지 · 제목으로 찾기",
                    "제목 · 촬영지로 찾기", "찾기 — 제목 · 촬영지", "촬영지·제목 찾기", "내 사진 찾기"]]))
                pg.evaluate("location.hash = '#learn'")
                pg.wait_for_timeout(900)
                print(' learn', pg.evaluate(M, ['#luSearch', ["예: 연주시차, 적색편이, v = H₀d, 흑점", "예: 연주시차, 적색편이, 흑점",
                    "예: 연주시차 · 적색편이 · 흑점", "예: 흑점, 연주시차"]]))
                pg.evaluate("location.hash = '#today'")
                pg.wait_for_timeout(900)
                print(' prov ', pg.evaluate(M, ['#provinceSelect', ["🏕️ 전국 관측 명소 (34곳)", "🏕️ 관측 명소 34곳", "🏕️ 관측 명소", "전남광주통합특별시"]]))
                print(' dist ', pg.evaluate(M, ['#districtSelect', ["서울 시·군·구 선택", "시·군·구 선택", "명소를 고르세요", "명소 고르기"]]))
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    run()

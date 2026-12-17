#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.185 탐색 — 「내일 밤」 레이어에서도 '오늘 밤'이라고 적히는 자리를 찾습니다.
   (지도·목록의 수치는 내일 밤인데 머리글은 오늘 밤 → 화면의 수치와 말이 어긋남)"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')

JS = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  const out = [];
  sec.querySelectorAll('*').forEach(el => {
    if (el.children.length) return;
    const t = (el.textContent || '').trim();
    if (!t) return;
    if (!/오늘 밤|내일 밤|오늘밤/.test(t)) return;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) return;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity === 0) return;
    out.push({cls: (el.className || el.tagName).toString().slice(0, 30), t: t.slice(0, 60),
              top: Math.round(r.top + window.scrollY)});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.wait_for_timeout(1500)
    print('--- 오늘 밤 (S.night=0)')
    for it in json.loads(pg.evaluate(JS)):
        print('   ', it['cls'], '|', it['t'])
    # 「내일 밤」 누르기
    btn = pg.query_selector('text=내일 밤')
    print('button?', bool(btn))
    if btn:
        btn.click()
        pg.wait_for_timeout(2200)
    print('--- 내일 밤 (S.night=1)')
    for it in json.loads(pg.evaluate(JS)):
        print('   ', it['cls'], '|', it['t'])
    # 목록 머리글들
    print('--- 머리글')
    print(pg.evaluate("""() => {
      const q = s => [...document.querySelectorAll(s)].map(e => e.innerText.replace(/\\s+/g, ' ').trim().slice(0, 80));
      return JSON.stringify({heads: q('#sites .krl-head, #sites .krl-head small'), mapNote: q('#sites .km-sub, #sites .kr-sum'), card: q('#krMapCard')}, null, 1);
    }"""))
    ctx.close()
    br.close()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 02시 — 글자 잘림 전수(360·390·1280): 글자 줄 상자가 요소 상자 밖으로 나가는 곳."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

CLIP = r"""() => {
  const out = [];
  const seen = {};
  const scroller = el => { for (let p = el; p && p !== document.body; p = p.parentElement) {
      const cs = getComputedStyle(p);
      if ((cs.overflowX === 'auto' || cs.overflowX === 'scroll') && p.scrollWidth > p.clientWidth + 1) return true; }
    return false; };
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    if (el.tagName === 'OPTION' || el.tagName === 'OPTGROUP') return;
    if (el.getAttribute('aria-hidden') === 'true') return;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) return;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) return;
    if (scroller(el)) return;
    if (cs.overflowX === 'visible' && el.children.length) return;   /* 컨테이너는 자식이 본다 */
    const clips = cs.overflowX !== 'visible' || el.tagName === 'SELECT' || el.tagName === 'INPUT';
    if (!clips) return;
    const txt = (el.tagName === 'SELECT' || el.tagName === 'INPUT')
      ? (el.value ? [...el.selectedOptions || []].map(o => o.textContent).join('') || el.value : (el.getAttribute('placeholder') || ''))
      : (el.textContent || '');
    if (!txt || !txt.trim()) return;
    if (el.tagName === 'SELECT' || el.tagName === 'INPUT') {
      /* 선택 상자·입력칸 — 글자 폭을 캔버스로 재어 안쪽 폭과 비교(오른쪽 화살표 몫 26px) */
      const c = document.createElement('canvas').getContext('2d');
      c.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
      const w = c.measureText(txt.trim()).width;
      const pad = parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight);
      const avail = r.width - pad - (el.tagName === 'SELECT' ? 30 : 2);
      if (w > avail + 0.5) out.push({ tag: el.tagName, cls: (el.id || el.className || '').toString().slice(0, 40),
        txt: txt.trim().slice(0, 40), need: Math.round(w), avail: Math.round(avail) });
      return;
    }
    const rg = document.createRange();
    let over = 0, sample = '';
    el.childNodes.forEach(n => {
      if (n.nodeType !== 3 || !n.textContent.trim()) return;
      rg.selectNodeContents(n);
      [...rg.getClientRects()].forEach(q => {
        const dx = q.right - (r.right - parseFloat(cs.paddingRight) + 1.5);
        if (dx > 1) { over = Math.max(over, dx); sample = n.textContent.trim().slice(0, 34); }
      });
    });
    if (over > 1) {
      const key = (el.className || el.tagName).toString().slice(0, 40) + '|' + Math.round(over);
      if (seen[key]) return; seen[key] = 1;
      out.push({ tag: el.tagName, cls: (el.className || '').toString().slice(0, 40), txt: sample,
        over: +over.toFixed(1), ell: cs.textOverflow });
    }
  });
  return JSON.stringify(out.slice(0, 14));
}"""


def run():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob) in [(360, 800, True), (390, 844, True), (1280, 800, False)]:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                            "localStorage.setItem('bw.cookie.hidden.v1','1');"
                            "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                            "}catch(e){}")
                pg.wait_for_timeout(1700)
                for v in VIEWS:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(700 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1700)
                    d = json.loads(pg.evaluate(CLIP))
                    if d:
                        print('\n== %dx%d #%s ==' % (w, h, v))
                        for x in d:
                            print('   ', x)
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    run()

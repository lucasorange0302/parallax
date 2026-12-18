#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 02시 — 전 화면 글자 잘림 전수(선택 상자·입력칸·버튼·칩), 360·390·1280."""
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

SCAN = r"""() => {
  const out = [];
  const seen = {};
  const c = document.createElement('canvas').getContext('2d');
  const measure = (el, t) => { const cs = getComputedStyle(el);
    c.font = (cs.fontStyle||'normal') + ' ' + cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
    const ls = parseFloat(cs.letterSpacing) || 0;
    return c.measureText(t).width + ls * t.length; };
  document.querySelectorAll('section[data-view]:not([hidden]) select, section[data-view]:not([hidden]) input, section[data-view]:not([hidden]) textarea, section[data-view]:not([hidden]) button, section[data-view]:not([hidden]) a[href]').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) return;
    if (el.closest('[hidden]')) return;
    let label = '';
    if (el.tagName === 'SELECT') {
      const o = el.selectedOptions && el.selectedOptions[0]; label = o ? o.textContent : '';
    } else if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA') {
      label = (el.value || el.placeholder || '');
      if (el.type === 'checkbox' || el.type === 'radio' || el.type === 'range' || el.type === 'date' || el.type === 'time' || el.type === 'number') return;
    } else {
      /* 안쪽에 블록 요소·다른 글자 상자가 있으면 그 요소가 책임집니다 */
      if (el.querySelector('select, input, textarea, svg, img, p, div, ul, ol, small, b, i, span')) {
        let own = ''; el.childNodes.forEach(n => { if (n.nodeType === 3) own += n.textContent; });
        if (!own.trim()) return; label = own.replace(/\s+/g, ' ').trim();
      } else {
        label = (el.textContent || '').replace(/\s+/g, ' ').trim();
      }
      /* 두 줄 이상으로 접히는 글자는 잘림이 아닙니다 */
      const lh = parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.3;
      if (cs.whiteSpace !== 'nowrap' && r.height > lh * 1.7) return;
    }
    label = label.trim();
    if (!label) return;
    const pad = parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight);
    const arrow = el.tagName === 'SELECT' ? 30 : 0;
    const avail = r.width - pad - arrow;
    const w = measure(el, label);
    /* 말줄임(text-overflow: ellipsis)은 의도된 것 — 그래도 얼마나 잘리는지는 남깁니다 */
    const ell = cs.textOverflow === 'ellipsis';
    const over = w - avail;
    if (over > 1.5) {
      const key = (el.id || el.className || el.tagName).toString().slice(0, 44) + '|' + Math.round(over);
      if (seen[key]) return; seen[key] = 1;
      out.push({ tag: el.tagName, cls: (el.id || el.className || '').toString().slice(0, 44),
        txt: label.slice(0, 42), need: Math.round(w), avail: Math.round(avail), over: Math.round(over), ell: ell });
    }
  });
  return JSON.stringify(out.sort((a, b) => b.over - a.over).slice(0, 10));
}"""


def run():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h) in [(360, 800), (390, 844), (1280, 800)]:
                mob = w < 700
                page = 'mobile.html' if mob else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try{document.getElementById('firstVisit').hidden=true;"
                            "localStorage.setItem('bw.cookie.hidden.v1','1');"
                            "document.querySelectorAll('.first-visit-wrap,.cookie-float').forEach(e=>e.style.display='none');"
                            "}catch(e){}")
                pg.wait_for_timeout(1700)
                for v in VIEWS:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(800 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1700)
                    d = json.loads(pg.evaluate(SCAN))
                    for x in d:
                        print('%dx%d #%-12s %-28s over %3d (%d/%d)%s | %s' % (
                            w, h, v, x['cls'], x['over'], x['need'], x['avail'],
                            ' ellipsis' if x['ell'] else '', x['txt']))
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    run()

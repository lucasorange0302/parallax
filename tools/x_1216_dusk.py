#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.174 — 폰 라이브 하늘 「☀️ 지금은 낮」/「🌆 아직 박명」 칩과 낮 안내 문구 확인."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

PROBE = r"""() => {
  const g = s => { const e = document.querySelector(s); if (!e) return null;
    const r = e.getBoundingClientRect(); const c = getComputedStyle(e);
    return { t: (e.textContent||'').replace(/\s+/g,' ').trim(), hidden: !!e.hidden, w: Math.round(r.width), h: Math.round(r.height),
             x: Math.round(r.x), y: Math.round(r.y), r: Math.round(r.right), b: Math.round(r.bottom),
             disp: c.display, color: c.color, title: e.getAttribute('title') || '', aria: e.getAttribute('aria-label') || '',
             cls: e.className }; };
  return JSON.stringify({ chip: g('#liveDayChip'), hint: g('#liveDayHint'), best: g('#liveBestRow'), note: g('#liveBestNote'),
    vw: innerWidth, vh: innerHeight });
}"""


def set_time(pg, hhmm):
    pg.evaluate("""(v) => {
      const card = document.getElementById('liveTimeCard');
      if (card && card.hidden) { const b = document.getElementById('liveTimeBtn'); if (b) b.click(); }
      const t = document.getElementById('ltcTime');
      t.value = v; t.dispatchEvent(new Event('change', { bubbles: true }));
    }""", hhmm)
    pg.wait_for_timeout(1200)


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as p:
            br = p.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
            for t in ('12:00', '17:40', '18:00', '19:30', '22:00'):
                set_time(pg, t)
                d = json.loads(pg.evaluate(PROBE))
                print(t, json.dumps({k: d[k] for k in ('chip', 'hint')}, ensure_ascii=False))
                print('    best:', d['best'] and d['best']['t'], '| note:', d['note'] and d['note']['t'])
            print('errs', errs[:4])
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()

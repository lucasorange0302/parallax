#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""쿠키 CFM 내부 상태 추적(임시 디버그)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
VIEW = sys.argv[2] if len(sys.argv) > 2 else 'records'

INIT = r"""() => {
  window.__trace = [];
  window.__CFDBG = (m) => {
    const t = window.__trace;
    if (!t.length || performance.now() - (t[t.length-1].t||0) > 180) {
      t.push({t: performance.now(), x: Math.round(m.x), y: Math.round(m.y),
              vx: Math.round(m.vx), vy: Math.round(m.vy), esc: m.escKey, escAt: Math.round(m.escAt||0),
              cls: (document.getElementById('cookieFloat')||{}).className});
      if (t.length > 600) t.shift();
    }
  };
  return 'ok';
}"""


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    try:
        with sync_playwright() as p:
            br = p.chromium.launch(args=['--no-sandbox'])
            ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                                 locale='ko-KR', timezone_id='Asia/Seoul')
            ctx.add_init_script("try{localStorage.setItem('bw.cookie.hidden.v1','0');"
                                "localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
            pg = ctx.new_page()
            pg.goto(base + '/mobile.html#' + VIEW, wait_until='load')
            try:
                pg.wait_for_load_state('networkidle', timeout=8000)
            except Exception:
                pass
            pg.evaluate(INIT)
            pg.wait_for_timeout(9000)
            rows = json.loads(pg.evaluate("JSON.stringify(window.__trace.slice(-26))"))
            t0 = rows[0]['t'] if rows else 0
            for r in rows:
                print('%5.2fs x=%3d y=%3d vx=%4d vy=%4d esc=%s %s' %
                      ((r['t'] - t0) / 1000.0, r['x'], r['y'], r['vx'], r['vy'], r['esc'], r['cls']))
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()

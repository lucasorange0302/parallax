#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.180 실험 — text-wrap: pretty / balance 를 넣으면 외톨이 줄이 어떻게 바뀌는지."""
import functools, http.server, json, pathlib, socketserver, sys, threading
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
CSS = sys.argv[1] if len(sys.argv) > 1 else ''


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


h = functools.partial(Q, directory=str(ROOT))
class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
srv = S(('127.0.0.1', 0), h)
threading.Thread(target=srv.serve_forever, daemon=True).start()
port = srv.server_address[1]

PROBE = r"""() => {
  function lines(el) {
    const rg = document.createRange(); rg.selectNodeContents(el);
    const rs = Array.from(rg.getClientRects()).filter(r => r.width > 1 && r.height > 1);
    const rows = [];
    for (const r of rs) {
      const hit = rows.find(x => Math.abs(x.y - r.top) < 6);
      if (hit) { hit.l = Math.min(hit.l, r.left); hit.r = Math.max(hit.r, r.right); }
      else rows.push({y: r.top, l: r.left, r: r.right});
    }
    if (!rows.length) return null;
    const w = el.getBoundingClientRect().width;
    const widths = rows.map(x => x.r - x.l);
    return {n: rows.length, w: Math.round(w), ratio: Math.round(100 * widths[widths.length - 1] / Math.max(1, w))};
  }
  const out = [];
  document.querySelectorAll('.section-sub, .hero-sub, .cat-panel-lead, h1, h2').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 60 || el.closest('[hidden]')) return;
    if (el.closest('section[data-view]') && el.closest('section[data-view]').hidden) return;
    const L = lines(el); if (!L) return;
    out.push({c: (el.className || el.tagName) + '', n: L.n, ratio: L.ratio,
              txt: (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 40)});
  });
  return JSON.stringify(out);
}"""

tot = 0; wid = 0; wid_list = []
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, hh, mob, page_name, tag) in [(390, 844, True, 'mobile.html', 'm390'), (1280, 800, False, 'desktop.html', 'd1280')]:
        ctx = br.new_context(viewport={'width': w, 'height': hh}, is_mobile=mob, has_touch=mob,
                             device_scale_factor=1)
        ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
        pg = ctx.new_page()
        pg.goto(f'http://127.0.0.1:{port}/{page_name}', wait_until='load')
        pg.wait_for_timeout(2000)
        if CSS:
            pg.add_style_tag(content=CSS)
        pg.wait_for_timeout(400)
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(550)
            for it in json.loads(pg.evaluate(PROBE)):
                tot += 1
                if it['n'] >= 2 and it['ratio'] < 30:
                    wid += 1
                    wid_list.append(f"{tag}_{st} {it['c'][:16]} n={it['n']} {it['ratio']}% {it['txt']}")
        ctx.close()
    br.close()
srv.shutdown()
print(f'CSS={"yes" if CSS else "no"} · 블록 {tot} · 외톨이 줄 {wid}')
for x in wid_list:
    print('  ', x)

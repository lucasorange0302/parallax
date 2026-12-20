#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.180 — 여러 폭에서 소개 문단 줄 수·외톨이 줄·「·」 시작 줄 점검."""
import functools, http.server, json, pathlib, socketserver, threading
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
      '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


h = functools.partial(Q, directory=str(ROOT))
class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
srv = S(('127.0.0.1', 0), h)
threading.Thread(target=srv.serve_forever, daemon=True).start()
port = srv.server_address[1]

PROBE = r"""() => {
  function lineTexts(el) {
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    const rows = []; let node;
    while ((node = walker.nextNode())) {
      const t = node.textContent; if (!t) continue;
      for (let i = 0; i < t.length; i++) {
        if (/\s/.test(t[i])) continue;
        const rg = document.createRange(); rg.setStart(node, i); rg.setEnd(node, i + 1);
        const r = rg.getBoundingClientRect(); if (r.width <= 0) continue;
        let row = rows.find(x => Math.abs(x.y - r.top) < 6);
        if (!row) { row = {y: r.top, l: r.left, rr: r.right, s: ''}; rows.push(row); }
        row.s += t[i]; row.l = Math.min(row.l, r.left); row.rr = Math.max(row.rr, r.right);
      }
    }
    rows.sort((a, b) => a.y - b.y);
    const w = el.getBoundingClientRect().width;
    const widths = rows.map(r => r.rr - r.l);
    return {n: rows.length, w: Math.round(w),
            ratio: Math.round(100 * widths[widths.length - 1] / Math.max(1, w)),
            lead: rows.map(r => r.s.slice(0, 2))};
  }
  const out = [];
  document.querySelectorAll('.section-sub, .hero-sub, .cat-panel-lead').forEach(el => {
    if (el.closest('[hidden]')) return;
    if (el.closest('section[data-view]') && el.closest('section[data-view]').hidden) return;
    if (el.getBoundingClientRect().width < 60) return;
    const L = lineTexts(el); if (!L.n) return;
    out.push(L);
  });
  const lg = document.querySelector('.krmap-legend');
  let legend = null;
  if (lg && !lg.hidden) {
    const ks = [...lg.querySelectorAll('.krl-key')].map(e => Math.round(e.getBoundingClientRect().top));
    legend = {rows: new Set(ks).size, ys: ks};
  }
  return JSON.stringify({leads: out, legend: legend});
}"""

for (w, hh, mob, path_) in [(360, 800, True, 'mobile.html'), (390, 844, True, 'mobile.html'),
                            (402, 874, True, 'mobile.html'), (768, 1024, False, 'desktop.html'),
                            (1024, 768, False, 'desktop.html'), (1280, 800, False, 'desktop.html')]:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx = br.new_context(viewport={'width': w, 'height': hh}, is_mobile=mob, has_touch=mob,
                             device_scale_factor=1, user_agent=UA if mob else None)
        ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
        pg = ctx.new_page()
        pg.goto(f'http://127.0.0.1:{port}/{path_}', wait_until='load')
        pg.wait_for_timeout(2000)
        tot = 0; wid = 0; dot = 0; maxn = 0; worst = []
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(500)
            d = json.loads(pg.evaluate(PROBE))
            for L in d['leads']:
                tot += 1
                maxn = max(maxn, L['n'])
                if L['n'] >= 4: worst.append(f"LONG {st} n={L['n']} w={L['w']} {''.join(L['lead'])}")
                if L['n'] >= 2 and L['ratio'] < 30:
                    wid += 1; worst.append(f"{st} n={L['n']} {L['ratio']}%")
                for i, ld in enumerate(L['lead']):
                    if i and ld and ld[0] in '·・,、)]}':
                        dot += 1; worst.append(f"{st} dot {ld}")
            if st == 'sites' and d['legend']:
                print(f'  {w} 범례 rows={d["legend"]["rows"]} ys={d["legend"]["ys"]}')
        print(f'{w}x{hh} 문단 {tot} · 최대 {maxn}줄 · 외톨이 {wid} · 「·」 시작 {dot} {worst[:4]}')
        ctx.close(); br.close()
srv.shutdown()

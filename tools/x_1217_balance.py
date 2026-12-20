#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.180 — 줄바꿈 균형(외톨이 줄) 측정. 390·1280 전 화면.
사용: python3 tools/x_1217_balance.py [url]"""
import functools, http.server, json, pathlib, socketserver, sys, threading
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
      '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
BASE = (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].startswith('http') else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = None
port = None
if not BASE:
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
    // 같은 줄(y) 묶기
    const rows = [];
    for (const r of rs) {
      const hit = rows.find(x => Math.abs(x.y - r.top) < 6);
      if (hit) { hit.l = Math.min(hit.l, r.left); hit.r = Math.max(hit.r, r.right); }
      else rows.push({y: r.top, l: r.left, r: r.right});
    }
    if (!rows.length) return null;
    const w = el.getBoundingClientRect().width;
    const widths = rows.map(x => x.r - x.l);
    return {n: rows.length, w: Math.round(w),
            last: Math.round(widths[widths.length - 1]),
            ratio: Math.round(100 * widths[widths.length - 1] / Math.max(1, w)),
            first: Math.round(widths[0]),
            uneven: Math.round(100 * Math.abs(widths[0] - widths[widths.length - 1]) / Math.max(1, w))};
  }
  const out = [];
  const sel = 'h1, h2.section-title, .section-head h2, .section-sub, .hero-sub, .cat-panel-lead, p.lead';
  document.querySelectorAll(sel).forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 60 || r.height < 8) return;
    if (el.closest('[hidden]')) return;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const L = lines(el);
    if (!L) return;
    out.push({c: el.className || el.tagName, tag: el.tagName, n: L.n, ratio: L.ratio,
              last: L.last, w: L.w, txt: (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 46)});
  });
  return JSON.stringify(out);
}"""

res = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob, page_name, tag) in [(390, 844, True, 'mobile.html', 'm390'), (1280, 800, False, 'desktop.html', 'd1280')]:
        ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=mob, has_touch=mob,
                             device_scale_factor=1, user_agent=UA if mob else None)
        ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
        pg = ctx.new_page()
        base = BASE or f'http://127.0.0.1:{port}'
        pg.goto(f'{base}/{page_name}', wait_until='load')
        pg.wait_for_timeout(2200)
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(650)
            try:
                res[f'{tag}_{st}'] = json.loads(pg.evaluate(PROBE))
            except Exception as e:
                print('ERR', tag, st, e)
        ctx.close()
    br.close()
if srv:
    srv.shutdown()

pathlib.Path('/workspace/tools-out').mkdir(exist_ok=True)
open('/workspace/tools-out/balance_1217.json', 'w').write(json.dumps(res, ensure_ascii=False, indent=1))
tot = 0; widow = 0; twoline = 0; twoline_bad = 0
for k, v in res.items():
    for it in v:
        tot += 1
        if it['n'] >= 2 and it['ratio'] < 30:
            widow += 1
            print('WIDOW', k, it['c'][:18], f"n={it['n']} ratio={it['ratio']}%", it['txt'])
        if it['n'] == 2:
            twoline += 1
            if abs(it['ratio'] - 50) > 14:
                twoline_bad += 1
print(f'\n총 {tot} · 외톨이 줄(<30%) {widow} · 두 줄 {twoline} 중 고르지 못한 줄 {twoline_bad}')

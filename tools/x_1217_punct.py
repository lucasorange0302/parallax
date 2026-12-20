#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.180 — 소개 문단의 줄 첫 글자·끝 글자 점검(「·」로 줄이 시작하는 자리 찾기)."""
import functools, http.server, json, pathlib, socketserver, threading
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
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
    const rows = [];
    let node;
    while ((node = walker.nextNode())) {
      const t = node.textContent; if (!t) continue;
      let i = 0;
      while (i < t.length) {
        const ch = t[i];
        if (/\s/.test(ch)) { i++; continue; }
        const rg = document.createRange();
        rg.setStart(node, i); rg.setEnd(node, i + 1);
        const r = rg.getBoundingClientRect();
        if (r.width > 0) {
          let row = rows.find(x => Math.abs(x.y - r.top) < 6);
          if (!row) { row = {y: r.top, s: ''}; rows.push(row); }
          row.s += ch;
        }
        i++;
      }
    }
    return rows.sort((a, b) => a.y - b.y).map(r => r.s);
  }
  const out = [];
  document.querySelectorAll('.section-sub, .hero-sub, .cat-panel-lead').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 60 || el.closest('[hidden]')) return;
    if (el.closest('section[data-view]') && el.closest('section[data-view]').hidden) return;
    const rows = lineTexts(el);
    out.push({c: el.className, n: rows.length,
              lead: rows.map(x => x.slice(0, 2)), tail: rows.map(x => x.slice(-2)),
              txt: rows.join(' / ').slice(0, 120)});
  });
  return JSON.stringify(out);
}"""

bad = []
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, hh, mob, page_name, tag) in [(390, 844, True, 'mobile.html', 'm390'), (1280, 800, False, 'desktop.html', 'd1280')]:
        ctx = br.new_context(viewport={'width': w, 'height': hh}, is_mobile=mob, has_touch=mob, device_scale_factor=1)
        ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');}catch(e){}")
        pg = ctx.new_page()
        pg.goto(f'http://127.0.0.1:{port}/{page_name}', wait_until='load')
        pg.wait_for_timeout(2000)
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(550)
            for it in json.loads(pg.evaluate(PROBE)):
                for i, ld in enumerate(it['lead']):
                    if i == 0:
                        continue
                    if ld and ld[0] in '·・,、)]}':
                        bad.append(f"{tag}_{st} 줄{i+1} 「{ld}」 {it['txt']}")
                # 줄이 「·」로 끝나고 다음 줄이 이어지는지도 표시
        ctx.close()
    br.close()
srv.shutdown()
print(f'「·」로 시작하는 줄 {len(bad)}')
for b in bad:
    print('  ', b)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.180 준비 — 화면 여백·모서리·높이·그림자 실제 값 수집(390·1280)."""
import functools, http.server, json, pathlib, socketserver, sys, threading
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
      '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


def server():
    h = functools.partial(Q, directory=str(ROOT))
    class S(socketserver.ThreadingTCPServer):
        allow_reuse_address = True
    s = S(('127.0.0.1', 0), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


PROBE = r"""() => {
  const vis = el => { const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return false;
    const cs = getComputedStyle(el);
    return cs.visibility !== 'hidden' && cs.display !== 'none' && cs.opacity !== '0'; };
  const out = {btn: [], card: [], gap: [], pad: []};
  document.querySelectorAll('button, .chip, .ghost, .pill, .btn, a.cta, .seg-btn, .tab').forEach(el => {
    if (!vis(el)) return;
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    out.btn.push({c: (el.className || '') + '', h: Math.round(r.height), r: cs.borderRadius,
      f: cs.fontSize, p: cs.padding, w: Math.round(r.width), sh: cs.boxShadow === 'none' ? '' : 'sh',
      t: (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 28)});
  });
  document.querySelectorAll('.panel, .card, .summary-card, .mini-card, .skc, .hero-card').forEach(el => {
    if (!vis(el)) return;
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    out.card.push({c: (el.className || '') + '', r: cs.borderRadius, p: cs.padding,
      m: cs.marginTop + '/' + cs.marginBottom, w: Math.round(r.width), b: cs.borderTopWidth,
      sh: cs.boxShadow === 'none' ? '' : 'sh'});
  });
  document.querySelectorAll('.stack, .row, .grid, .cards, .list').forEach(el => {
    if (!vis(el)) return;
    const cs = getComputedStyle(el);
    out.gap.push({c: (el.className || '') + '', g: cs.gap, d: cs.display});
  });
  return JSON.stringify(out);
}"""

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'learn', 'notices']
srv = server()
port = srv.server_address[1]
res = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, mob, page_name) in [(390, 844, True, 'mobile.html'), (1280, 800, False, 'desktop.html')]:
        ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=mob, has_touch=mob,
                             device_scale_factor=2, user_agent=UA if mob else None)
        pg = ctx.new_page()
        pg.goto(f'http://127.0.0.1:{port}/{page_name}', wait_until='load')
        pg.wait_for_timeout(2200)
        for st in STATES:
            try:
                pg.evaluate("s => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(700)
                res[f'{w}_{st}'] = json.loads(pg.evaluate(PROBE))
            except Exception as e:
                print('ERR', w, st, e)
        ctx.close()
    br.close()
srv.shutdown()
pathlib.Path('/workspace/tools-out').mkdir(exist_ok=True)
open('/workspace/tools-out/probe_1217.json', 'w').write(json.dumps(res, ensure_ascii=False, indent=1))

# 집계
from collections import Counter
rad = Counter(); ht = Counter(); fs = Counter(); pad = Counter(); gap = Counter(); sh = Counter()
for k, v in res.items():
    for b in v['btn']:
        rad[b['r']] += 1; ht[(b['h'] // 2 * 2)] += 1; fs[b['f']] += 1; pad[b['p']] += 1; sh[b['sh']] += 1
    for c in v['card']:
        rad['CARD ' + c['r']] += 1; pad['CARD ' + c['p']] += 1; sh['CARD ' + c['sh']] += 1
    for g in v['gap']:
        gap[g['g']] += 1
print('== 버튼 모서리 ==', rad.most_common())
print('== 버튼 높이 ==', sorted(ht.items()))
print('== 버튼 글자 ==', fs.most_common())
print('== 안쪽 여백 ==', pad.most_common(24))
print('== gap ==', gap.most_common(16))
print('== 그림자 ==', sh.most_common())

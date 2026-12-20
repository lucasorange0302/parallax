#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.180 — 첫 화면 문단·안내 버튼·지도 범례 실측(전/후 비교용).
사용: python3 tools/x_1217_before.py [url]"""
import functools, http.server, json, pathlib, socketserver, sys, threading
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
      '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
BASE = (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].startswith('http') else '').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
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
    const rows = [];
    for (const r of rs) {
      const hit = rows.find(x => Math.abs(x.y - r.top) < 6);
      if (hit) { hit.l = Math.min(hit.l, r.left); hit.r = Math.max(hit.r, r.right); }
      else rows.push({y: r.top, l: r.left, r: r.right});
    }
    if (!rows.length) return null;
    const w = el.getBoundingClientRect().width;
    const widths = rows.map(x => x.r - x.l);
    return {n: rows.length, w: Math.round(w), last: Math.round(widths[widths.length - 1]),
            ratio: Math.round(100 * widths[widths.length - 1] / Math.max(1, w))};
  }
  const out = {lead: [], fv: null, legend: null};
  const sel = '.section-sub, .hero-sub, .cat-panel-lead';
  document.querySelectorAll(sel).forEach(el => {
    if (el.closest('[hidden]')) return;
    const sec = el.closest('section[data-view]');
    const vis = !!(sec && !sec.hidden) || (el.offsetWidth > 0 && el.offsetHeight > 0);
    if (!vis) return;
    const r = el.getBoundingClientRect();
    if (r.width < 60) return;
    const L = lines(el);
    if (!L) return;
    out.lead.push({view: sec ? sec.id : '', c: el.className, chars: (el.textContent || '').trim().length,
                   h: Math.round(r.height), n: L.n, ratio: L.ratio, w: L.w});
  });
  const fv = document.getElementById('firstVisit');
  if (fv && !fv.hidden) {
    const r = fv.getBoundingClientRect();
    const bs = Array.from(fv.querySelectorAll('button')).map(b => {
      const br = b.getBoundingClientRect();
      return {t: (b.textContent || '').trim(), w: Math.round(br.width), h: Math.round(br.height)};
    });
    const txt = fv.querySelector('.fv-txt');
    out.fv = {h: Math.round(r.height), top: Math.round(r.top), btns: bs,
              textLines: txt ? (lines(txt) || {}).n : null,
              spanLines: txt ? (lines(txt.querySelector('span')) || {}).n : null};
  }
  const lg = document.querySelector('.krmap-legend, .map-legend, .legend');
  if (lg && !lg.hidden) {
    const rl = lg.getBoundingClientRect();
    const items = Array.from(lg.querySelectorAll('span, li, .lg-item')).map(e => {
      const b = e.getBoundingClientRect();
      return {t: (e.textContent || '').trim().slice(0, 14), y: Math.round(e.top), x: Math.round(b.left),
              w: Math.round(b.width), vis: b.width > 1};
    }).filter(e => e.vis);
    const rows = new Set(items.map(i => i.y));
    out.legend = {rows: rows.size, w: Math.round(rl.width), items};
  }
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
open(f'/workspace/tools-out/v3180_{TAG}.json', 'w').write(json.dumps(res, ensure_ascii=False, indent=1))
lead_chars = 0; lead_n = 0; widows = 0; lines_tot = 0; h_tot = 0
for k, v in res.items():
    for it in v['lead']:
        lead_chars += it['chars']; lead_n += 1; lines_tot += it['n']; h_tot += it['h']
        if it['n'] >= 2 and it['ratio'] < 30:
            widows += 1
print(f'소개 문단 {lead_n}개 · 글자 합 {lead_chars} · 줄 합 {lines_tot} · 높이 합 {h_tot}px · 외톨이 줄 {widows}')
for k, v in res.items():
    if v['fv']:
        print('첫 방문 배너', k, v['fv'])
for k, v in res.items():
    if v['legend']:
        print('범례', k, 'rows', v['legend']['rows'], [i['t'] for i in v['legend']['items']],
              [i['y'] for i in v['legend']['items']])

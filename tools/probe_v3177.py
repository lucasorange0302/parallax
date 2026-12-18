#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.177 탐색 — ① 레드라이트에 남은 초록 계열 ② 「가장 좋은 관측 시간」 구간 ③ 화면 훑기"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
WHICH = sys.argv[2] if len(sys.argv) > 2 else 'all'

GREEN = r"""(keys) => {
  let host = document.getElementById('probeFigs');
  if (!host) { host = document.createElement('div'); host.id = 'probeFigs';
    host.style.cssText = 'position:fixed;left:0;top:0;width:390px;z-index:1;background:#000'; document.body.appendChild(host); }
  const strong = c => { const m = String(c).match(/[\d.]+/g); if (!m) return null;
    const r = +m[0], g = +m[1], b = +m[2], a = m.length > 3 ? +m[3] : 1;
    if (a < 0.2) return null;
    return (g > r + 25 && g > b + 10) ? String(c) : null; };
  const seen = {};
  const perFig = {};
  keys.forEach(k => {
    host.innerHTML = window.LearnFigs.html(k);
    host.querySelectorAll('svg, svg *').forEach(el => {
      const cs = getComputedStyle(el);
      [['fill', cs.fill], ['stroke', cs.stroke], ['color', cs.color]].forEach(p => {
        const v = strong(p[1]);
        if (v) {
          const key = el.tagName + '|' + p[0] + '|' + v + '|' + (el.getAttribute('class') || el.getAttribute('fill') || el.getAttribute('stroke') || '');
          seen[key] = (seen[key] || 0) + 1;
          perFig[k] = (perFig[k] || 0) + 1;
        }
      });
    });
  });
  host.innerHTML = '';
  return JSON.stringify({ n: Object.keys(seen).length, keys: seen, perFig: perFig });
}
"""

GREEN_ALL = r"""() => {
  const strong = c => { const m = String(c).match(/[\d.]+/g); if (!m) return null;
    const r = +m[0], g = +m[1], b = +m[2], a = m.length > 3 ? +m[3] : 1;
    if (a < 0.2) return null;
    return (g > r + 25 && g > b + 10) ? String(c) : null; };
  const hits = [];
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const list = [];
    ['color', 'backgroundColor', 'fill', 'stroke'].forEach(k => { const v = strong(cs[k]); if (v) list.push(k + '=' + v); });
    if (list.length) hits.push({ cls: (el.className || el.tagName).toString().slice(0, 40), v: list.slice(0, 3) });
  });
  return JSON.stringify({ n: hits.length, hits: hits.slice(0, 14) });
}
"""

REC = r"""() => {
  const q = s => { const e = document.querySelector(s); return e ? e.textContent.replace(/\s+/g, ' ').trim() : null; };
  const best = [...document.querySelectorAll('.cc-sc.is-best')].map(e => e.textContent.trim());
  const cols = [...document.querySelectorAll('.cc-col.is-best .cc-h')].map(e => e.textContent.trim());
  const scores = [...document.querySelectorAll('.cc-sc')].map(e => ({ v: e.textContent.trim(), best: e.classList.contains('is-best') }));
  return JSON.stringify({ rec: q('.cc-recommend'), best: best, cols: cols, scores: scores, hero: q('#cloudFoot') });
}
"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        if WHICH in ('all', 'green'):
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
            pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
            pg.wait_for_timeout(1500)
            pg.keyboard.press('r')
            pg.wait_for_timeout(500)
            keys = pg.evaluate("() => window.LearnFigs.keys")
            print('figs', len(keys))
            print(json.dumps(json.loads(pg.evaluate(GREEN, keys)), ensure_ascii=False, indent=1)[:6000])
            print('--- 20화면 초록')
            for v in ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
                      'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
                      'lab', 'manual', 'mypage']:
                pg.evaluate("location.hash = '#%s'" % v)
                pg.wait_for_timeout(650 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1500)
                d = json.loads(pg.evaluate(GREEN_ALL))
                if d['n']:
                    print(v, d['n'], json.dumps(d['hits'][:8], ensure_ascii=False))
            print('errs', errs[:3])
            ctx.close()
        if WHICH in ('all', 'rec'):
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.evaluate("try{document.getElementById('firstVisit').hidden=true}catch(e){}")
            pg.wait_for_timeout(1500)
            print('date now', pg.evaluate("() => OneulBam.state.dateStr"))
            # 12/31 로 옮기기
            pg.evaluate("""() => {
              const inp = document.getElementById('dateInput');
              if (inp) { inp.value = '2026-12-31'; inp.dispatchEvent(new Event('change', {bubbles:true})); }
            }""")
            pg.wait_for_timeout(2500)
            print('date', pg.evaluate("() => OneulBam.state.dateStr"))
            print(json.dumps(json.loads(pg.evaluate(REC)), ensure_ascii=False, indent=1)[:2500])
            print('errs', errs[:3])
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()


if __name__ == '__main__':
    main()

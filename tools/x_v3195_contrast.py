#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.192 — 20화면 가독성(대비·글자 크기) 실측."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const bgOf = el => { let n = el, stack = []; while (n && n !== document.documentElement) {
      const c = parse(getComputedStyle(n).backgroundColor); if (c && c.a > 0.02) stack.push(c); if (c && c.a >= 0.99) break; n = n.parentElement; }
    stack.reverse(); let base = {r:6,g:8,b:14,a:1}; stack.forEach(c => { base = mix(c, base); }); return base; };
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const low = [], tiny = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    const t = (node.nodeValue || '').trim(); if (!t) continue;
    const el = node.parentElement; if (!el) continue;
    if (!vis.some(v => v.contains(el))) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    if (el.closest('[hidden]')) continue;
    const fs = parseFloat(cs.fontSize);
    const fw = parseInt(cs.fontWeight, 10) || 400;
    if (fs < 11) tiny.push({t: t.slice(0, 25), fs: +fs.toFixed(1), cls: (el.className || '').toString().slice(0, 30)});
    const col = parse(cs.color); if (!col) continue;
    const bg = bgOf(el); const fg = col.a < 1 ? mix(col, bg) : col;
    const cr = ratio(fg, bg);
    const large = fs >= 18.66 || (fs >= 14 && fw >= 700);
    const need = large ? 3.0 : 4.5;
    if (cr < need - 0.02) {
      low.push({t: t.slice(0, 30), cr: +cr.toFixed(2), fs: +fs.toFixed(1), fw,
        color: cs.color, bg: `rgb(${Math.round(bg.r)},${Math.round(bg.g)},${Math.round(bg.b)})`,
        cls: (el.className || '').toString().slice(0, 35), tag: el.tagName});
    }
  }
  return JSON.stringify({low, tiny: tiny.slice(0, 40), nTiny: tiny.length});
}"""


def run(red):
    out = {}
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = T.local_server()
        init = "try{localStorage.setItem('ob.red','1');}catch(e){}" if red else ""
        pg_mode = 'mobile'
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True, init_extra=init)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            d = json.loads(pg.evaluate(JS))
            out[st] = d
            print(('RED ' if red else 'NRM ') + st, 'low', len(d['low']), 'tiny', d['nTiny'], flush=True)
        ctx.close()
        br.close()
        srv.shutdown()
    return out


res = {'normal': run(False), 'red': run(True)}
pathlib.Path('/workspace/tmp/v3195_contrast.json').write_text(json.dumps(res, ensure_ascii=True, indent=1), encoding='utf-8')
print('saved')

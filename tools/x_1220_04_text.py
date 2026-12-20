#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.205 — 전 화면 텍스트 덤프 + 대비 재측정(그라디언트/이미지 배경 제외) + 탭 ARIA."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

CONTRAST = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  function baseOf(el) {
    let n = el, stack = [];
    while (n && n !== document.documentElement) {
      const cs = getComputedStyle(n);
      if (cs.backgroundImage && cs.backgroundImage !== 'none' && cs.backgroundImage.indexOf('gradient') >= 0) return null;
      const c = parse(cs.backgroundColor);
      if (c && c.a > 0.02) stack.push(c);
      if (c && c.a >= 0.99) break;
      n = n.parentElement;
    }
    stack.reverse(); let base = {r: 6, g: 8, b: 14, a: 1}; stack.forEach(c => { base = mix(c, base); });
    return base;
  }
  const out = [];
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT);
  let t; const seen = new Set();
  while ((t = w.nextNode())) {
    const txt = (t.nodeValue || '').trim(); if (!txt) continue;
    const el = t.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg')) continue;
    if (el.closest('button:disabled, [aria-hidden="true"]')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    if (cs.webkitTextFillColor === 'rgba(0, 0, 0, 0)' || cs.color === 'rgba(0, 0, 0, 0)') continue;
    let op = 1, n = el; while (n && n !== document.documentElement) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) continue;
    seen.add(el);
    const col = parse(cs.color); if (!col) continue;
    const base = baseOf(el); if (!base) continue;
    const fg = col.a < 1 ? mix(col, base) : col;
    const cr = ratio(fg, base);
    const fs = parseFloat(cs.fontSize); const fw = +cs.fontWeight || 400;
    const large = fs >= 24 || (fs >= 18.66 && fw >= 700);
    const need = large ? 3.0 : 4.5;
    if (cr < need) out.push({cr: Math.round(cr * 100) / 100, need, fs: Math.round(fs * 10) / 10, cls: (el.className || el.tagName).toString().slice(0, 36), t: txt.slice(0, 30)});
  }
  return JSON.stringify(out);
}"""

TABS = r"""() => {
  const out = [];
  document.querySelectorAll('[role=tab]').forEach(t => {
    const sel = t.getAttribute('aria-selected');
    out.push({id: t.id, sel, href: t.getAttribute('href'), ctrl: t.getAttribute('aria-controls'), tabindex: t.getAttribute('tabindex'), vis: t.getClientRects().length > 0});
  });
  const tabs = document.querySelectorAll('[role=tablist]');
  return JSON.stringify({tabs: tabs.length, items: out.filter(x => x.id.startsWith('hubTab') || x.vis).slice(0, 30)});
}"""

report = {'contrast': {}, 'tabs': {}, 'text': {}}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(1800)
        for mode in ['normal', 'red']:
            pg.evaluate("m => document.body.classList.toggle('red', m === 'red')", mode)
            pg.wait_for_timeout(150)
            agg = {}
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0,0); }", st)
                pg.wait_for_timeout(600 if st not in ('live','skymap','sites','spacearchive','news') else 1000)
                for r in json.loads(pg.evaluate(CONTRAST)):
                    k = (r['cls'], r['t'][:14], r['cr'], r['fs'])
                    if k not in agg: agg[k] = {**r, 'st': [st]}
                    elif st not in agg[k]['st']: agg[k]['st'].append(st)
                if mode == 'normal' and w == 390:
                    txt = pg.evaluate(r"""() => {
                      const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
                      if (!vis) return '';
                      const arr = [];
                      vis.querySelectorAll('h1,h2,h3,h4,p,li,button,label,summary,th,td,dt,dd,caption,.panel-note,.field-label,.chip,.badge,.tag,.mini-btn,a').forEach(e => {
                        if (e.closest('[hidden]')) return;
                        const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
                        const t = (e.innerText || '').trim().replace(/\s+/g, ' ');
                        if (t && t.length < 300) arr.push(t);
                      });
                      return [...new Set(arr)].join('\n');
                    }""")
                    report['text'][st] = txt
                if mode == 'normal' and st == 'today' and w == 390:
                    report['tabs'] = json.loads(pg.evaluate(TABS))
            rows = sorted(agg.values(), key=lambda x: x['cr'])
            report['contrast']['%dx%d_%s' % (w, h, mode)] = rows
            print('CONTRAST %dx%d %s — %d' % (w, h, mode, len(rows)), flush=True)
            for r in rows[:20]:
                print('  %.2f/%.1f %.1fpx .%s [%s] %s' % (r['cr'], r['need'], r['fs'], r['cls'], ','.join(r['st'][:3]), r['t'][:40]), flush=True)
        ctx.close()
    br.close()

pathlib.Path('/workspace/tmp/v3206/text_dump.json').write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')
print('TABS', json.dumps(report['tabs'], ensure_ascii=False)[:800])
print('WROTE')

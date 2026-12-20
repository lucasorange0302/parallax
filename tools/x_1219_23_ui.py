#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.203 실서버 — 조작 요소 테두리·면의 비텍스트 대비(WCAG 1.4.11 3:1) 실측."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'before'
if MODE == 'before':
    BASE = 'https://parallax-kr.vercel.app'; srv = None
else:
    srv, BASE = T.local_server()

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

NTC = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const opaque = el => { let n = el, st = []; while (n && n !== document.documentElement) { const c = parse(getComputedStyle(n).backgroundColor); if (c && c.a > 0.02) { st.push(c); if (c.a >= 0.99) break; } n = n.parentElement; } st.reverse(); let base = {r:6,g:8,b:14,a:1}; st.forEach(c => base = mix(c, base)); return base; };
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = []; const seen = new Set();
  const sels = 'button, a.btn, a.chip, input:not([type=hidden]), select, textarea, summary, [role=button], .chip, .tab, .tier-tab, .cat-tab, .hub-tab, .check-inline, .check-item, .src-link, .mini-btn, .icon-btn';
  vis.querySelectorAll(sels).forEach(e => {
    if (e.closest('[hidden]') || e.closest('svg')) return;
    const r = e.getBoundingClientRect(); if (r.width < 8 || r.height < 8) return;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (e.disabled) return;
    // only boundary: border or own background
    const bw = parseFloat(cs.borderTopWidth) || 0;
    const bc = parse(cs.borderTopColor);
    const own = parse(cs.backgroundColor);
    const bgOuter = opaque(e.parentElement || document.body);
    const bgInner = opaque(e);
    let kind = null, cr = null;
    if (bw >= 0.5 && bc && bc.a > 0.05) { kind = 'border'; cr = ratio(bc.a < 1 ? mix(bc, bgOuter) : bc, bgOuter); }
    else if (own && own.a > 0.05) { kind = 'fill'; cr = ratio(own.a < 1 ? mix(own, bgOuter) : own, bgOuter); }
    else return;
    if (cr == null || cr >= 3.0) return;
    const key = (e.className || e.tagName).toString().slice(0, 30) + '|' + kind + '|' + (e.innerText || e.id || '').trim().slice(0, 14);
    if (seen.has(key)) return; seen.add(key);
    out.push({tag: e.tagName, cls: (e.className || '').toString().slice(0, 30), id: e.id || '', kind,
      cr: Math.round(cr * 100) / 100, bw, bcol: cs.borderTopColor, bg: cs.backgroundColor,
      t: (e.innerText || e.getAttribute('aria-label') || e.id || '').trim().replace(/\s+/g, ' ').slice(0, 24)});
  });
  return JSON.stringify(out);
}"""

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        agg = {}
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(800 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1300)
            for r in json.loads(pg.evaluate(NTC)):
                k = (r['tag'], r['cls'], r['id'], r['kind'], r['t'][:14])
                if k not in agg: agg[k] = dict(r, st=[st])
                elif st not in agg[k]['st']: agg[k]['st'].append(st)
        rows = sorted(agg.values(), key=lambda x: x['cr'])
        res[str(w)] = rows
        print('=== %d — 3:1 미만 묶음 %d' % (w, len(rows)), flush=True)
        for r in rows[:40]:
            print('  %.2f %-5s %.1fpx .%s#%s [%s] %s' % (r['cr'], r['kind'], r['bw'], r['cls'][:24], r['id'], ','.join(r['st'][:3]), r['t'][:22]), flush=True)
        ctx.close()
    br.close()
if srv: srv.shutdown()
pathlib.Path('/workspace/tmp/v3204_probe').mkdir(parents=True, exist_ok=True)
pathlib.Path('/workspace/tmp/v3204_probe/ntc_%s.json' % MODE).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE')

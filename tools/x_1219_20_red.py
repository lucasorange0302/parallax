#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 실서버 — 레드라이트 모드에서 붉지 않은 색(초록·파랑)이 남아 있는지."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

HUE = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const hue = c => { const r = c.r/255, g = c.g/255, b = c.b/255; const mx = Math.max(r,g,b), mn = Math.min(r,g,b);
    if (mx === mn) return {h: 0, s: 0}; const d = mx - mn; let h = mx === r ? ((g-b)/d + (g < b ? 6 : 0)) : mx === g ? (b-r)/d + 2 : (r-g)/d + 4;
    h *= 60; const l = (mx + mn) / 2; const s = d === 0 ? 0 : d / (1 - Math.abs(2*l - 1)); return {h, s}; };
  const out = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(out);
  const seen = new Set();
  vis.querySelectorAll('*').forEach(e => {
    if (e.closest('[hidden]') || e.closest('svg')) return;
    const r = e.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none') return;
    let op = 1, n = e; while (n && n !== document.documentElement) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.08) return;
    for (const prop of ['color', 'backgroundColor', 'borderTopColor', 'outlineColor']) {
      const c = parse(cs[prop]); if (!c || c.a < 0.08) continue;
      const hs = hue(c); if (hs.s < 0.22) continue;
      if (hs.h > 12 && hs.h < 340) {
        const key = prop + '|' + (e.className || e.tagName).toString().slice(0, 30) + '|' + Math.round(hs.h);
        if (seen.has(key)) continue; seen.add(key);
        out.push({prop, h: Math.round(hs.h), s: Math.round(hs.s * 100) / 100, rgb: [c.r, c.g, c.b],
          cls: (e.className || e.tagName).toString().slice(0, 32), t: (e.innerText || '').trim().slice(0, 20)});
      }
    }
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    red = pg.evaluate("() => document.body.classList.contains('red')")
    print('red =', red)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(750 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1250)
        rows = json.loads(pg.evaluate(HUE))
        if rows:
            print('===', st, len(rows))
            for r in rows[:12]: print('   ', json.dumps(r, ensure_ascii=False))
    ctx.close(); br.close()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 실서버 — placeholder 대비 · 키보드 포커스 표시 · 비활성 상태."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'lab', 'manual', 'mypage']

PH = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const out = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(out);
  vis.querySelectorAll('input[placeholder], textarea[placeholder]').forEach(e => {
    if (e.closest('[hidden]')) return;
    const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(e, '::placeholder');
    const col = parse(cs.color) || parse(getComputedStyle(e).color);
    const bg = parse(getComputedStyle(e).backgroundColor) || {r:10,g:14,b:24,a:1};
    const cr = ratio(col.a < 1 ? mix(col, bg) : col, bg);
    const fs = parseFloat(cs.fontSize) || parseFloat(getComputedStyle(e).fontSize);
    out.push({id: e.id || e.className, cr: Math.round(cr*100)/100, fs: Math.round(fs*10)/10, ph: (e.getAttribute('placeholder') || '').slice(0, 20), col: cs.color, bg: getComputedStyle(e).backgroundColor});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(750 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1250)
        rows = json.loads(pg.evaluate(PH))
        for r in rows:
            print('PH', st, json.dumps(r, ensure_ascii=False))
    ctx.close()

    # focus visibility: tab through first 25 focusables on today/catalog at 1280
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    print('--- focus test desktop today')
    seen = 0
    for i in range(40):
        pg.keyboard.press('Tab'); pg.wait_for_timeout(60)
        d = json.loads(pg.evaluate("""() => { const e = document.activeElement; if (!e) return JSON.stringify(null);
          const cs = getComputedStyle(e); const r = e.getBoundingClientRect();
          return JSON.stringify({tag: e.tagName, id: e.id || '', cls: (e.className||'').toString().slice(0,26),
            outline: cs.outlineStyle + ' ' + cs.outlineWidth + ' ' + cs.outlineColor, shadow: cs.boxShadow.slice(0, 50), w: Math.round(r.width), h: Math.round(r.height),
            t: (e.innerText || e.getAttribute('aria-label') || e.getAttribute('placeholder') || '').trim().slice(0, 20)}); }"""))
        if d:
            seen += 1
            nofocus = d['outline'].startswith('none') and (d['shadow'] in ('none', ''))
            if nofocus: print('  NOFOCUS', json.dumps(d, ensure_ascii=False))
            elif seen <= 6: print('  focus', json.dumps(d, ensure_ascii=False))
    print('  focusables seen', seen)
    ctx.close(); br.close()

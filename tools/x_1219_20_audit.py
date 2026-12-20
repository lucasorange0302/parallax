#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.202 실서버 — 남은 품질 후보 찾기: 실제 누름 면 · 작은 글자 · 진짜 대비 · 외톨이 줄."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

# 1) 실제 누름 면 — 보이는 조작의 세로 hit 높이(±30px 훑기)
HIT = r"""(minH) => {
  const out = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(out);
  const els = vis.querySelectorAll('button, a[href], [role=button], summary, label, select, input:not([type=hidden]), [tabindex]');
  const seen = new Set();
  els.forEach(e => {
    if (e.closest('[hidden]')) return;
    if (e.matches('input[type=checkbox], input[type=radio]') && e.closest('label')) return;
    if (e.matches('input[type=range]')) return;
    const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (e.closest('svg')) return;
    if (e.disabled) return;
    e.scrollIntoView({block: 'center', behavior: 'instant'});
    const r2 = e.getBoundingClientRect();
    const cx = r2.left + r2.width / 2;
    let cy = r2.top + r2.height / 2;
    if (cy < 0 || cy > innerHeight) return;
    const ok = x => !!x && (x === e || e.contains(x) || (e.htmlFor && x.id === e.htmlFor) || (x.closest && x.closest('label') === e));
    if (!ok(document.elementFromPoint(cx, cy))) {
      // try a point inside element
      let found = false;
      for (let fy = 0.3; fy <= 0.8 && !found; fy += 0.2) for (let fx = 0.2; fx <= 0.8 && !found; fx += 0.2) {
        if (ok(document.elementFromPoint(r2.left + r2.width * fx, r2.top + r2.height * fy))) { cy = r2.top + r2.height * fy; found = true; }
      }
      if (!found) return;
    }
    let top = r2.top, bot = r2.bottom;
    for (let y = r2.top - 0.5; y > r2.top - 34; y -= 0.5) { if (ok(document.elementFromPoint(cx, y))) top = y; else break; }
    for (let y = r2.bottom + 0.5; y < r2.bottom + 34; y += 0.5) { if (ok(document.elementFromPoint(cx, y))) bot = y; else break; }
    const hitH = Math.round(bot - top);
    if (hitH >= minH) return;
    const key = e.tagName + '|' + (e.id || '') + '|' + (e.className || '').toString().slice(0, 30) + '|' + (e.innerText || '').trim().slice(0, 16);
    if (seen.has(key)) return; seen.add(key);
    out.push({tag: e.tagName, id: e.id || '', cls: (e.className || '').toString().slice(0, 34),
      w: Math.round(r2.width), h: Math.round(r2.height), hitH,
      t: (e.innerText || e.getAttribute('aria-label') || e.getAttribute('title') || '').trim().replace(/\s+/g, ' ').slice(0, 30)});
  });
  return JSON.stringify(out);
}"""

SMALL = r"""() => {
  const out = []; const seen = new Set();
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(out);
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el || el.closest('[hidden]') || el.closest('svg')) continue;
    if (seen.has(el)) continue; seen.add(el);
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const fs = parseFloat(cs.fontSize);
    if (fs < 11) out.push({fs: +fs.toFixed(2), cls: (el.className || el.tagName).toString().slice(0, 34), t: t.slice(0, 26)});
  }
  return JSON.stringify(out);
}"""

ORPHAN = r"""() => {
  const out = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify(out);
  vis.querySelectorAll('p, li, .sub, .hint, .note, .intro, .desc, .lead, dd, .tcap, .scap').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 120 || r.height < 20) return;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const txt = (el.innerText || '').trim(); if (!txt || txt.length < 18) return;
    if (el.children.length && [...el.children].some(c => c.innerText && c.innerText.trim().length > 4)) return;
    const range = document.createRange(); range.selectNodeContents(el);
    const rects = [...range.getClientRects()].filter(x => x.width > 1 && x.height > 2);
    if (rects.length < 2) return;
    const maxW = Math.max(...rects.map(x => x.width));
    const last = rects[rects.length - 1];
    if (last.width < maxW * 0.22 && last.width < 80) out.push({cls: (el.className || el.tagName).toString().slice(0, 30), lw: Math.round(last.width), mw: Math.round(maxW), t: txt.slice(-24)});
  });
  return JSON.stringify(out);
}"""

# contrast: skip gradient text (background-clip:text / color transparent) and gradient-background buttons
CONTRAST = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = [];
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let t; const seen = new Set();
  while ((t = w.nextNode())) {
    const txt = (t.nodeValue || '').trim(); if (!txt) continue;
    const el = t.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg')) continue;
    if (el.closest('button:disabled, [aria-hidden="true"]')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    if (cs.webkitTextFillColor === 'rgba(0, 0, 0, 0)' || cs.color === 'rgba(0, 0, 0, 0)') continue;
    if (cs.webkitBackgroundClip === 'text' || cs.backgroundClip === 'text') continue;
    let op = 1, n = el; while (n && n !== document.documentElement) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) continue;
    seen.add(el);
    // background: if ancestor has background-image gradient → skip (can't compute)
    let n2 = el, grad = false; while (n2 && n2 !== document.documentElement) { const c2 = getComputedStyle(n2); if (c2.backgroundImage && c2.backgroundImage !== 'none') { grad = true; break; } n2 = n2.parentElement; }
    if (grad) continue;
    const col = parse(cs.color); if (!col) continue;
    let base = {r: 6, g: 8, b: 14, a: 1}, stack = [], nn = el;
    while (nn && nn !== document.documentElement) { const c2 = parse(getComputedStyle(nn).backgroundColor); if (c2 && c2.a > 0.02) stack.push(c2); if (c2 && c2.a >= 0.99) break; nn = nn.parentElement; }
    stack.reverse(); stack.forEach(c => { base = mix(c, base); });
    const fg = col.a < 1 ? mix(col, base) : col;
    const cr = ratio(fg, base);
    const fs = parseFloat(cs.fontSize); const fw = +cs.fontWeight || 400;
    const large = fs >= 24 || (fs >= 18.66 && fw >= 700);
    const need = large ? 3.0 : 4.5;
    if (cr < need) out.push({cr: Math.round(cr * 100) / 100, need, fs: Math.round(fs * 10) / 10, cls: (el.className || el.tagName).toString().slice(0, 36), t: txt.slice(0, 30)});
  }
  return JSON.stringify(out);
}"""

rep = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        hits, small, orph, contr = [], [], [], []
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(750 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1250)
            for x in json.loads(pg.evaluate(HIT, 30)): hits.append({'st': st, **x})
            if st not in ('notices', 'news', 'spacearchive'):
                for x in json.loads(pg.evaluate(SMALL)): small.append({'st': st, **x})
                for x in json.loads(pg.evaluate(ORPHAN)): orph.append({'st': st, **x})
                for x in json.loads(pg.evaluate(CONTRAST)): contr.append({'st': st, **x})
        rep[str(w)] = {'hits': hits, 'small': small, 'orphan': orph, 'contrast': contr}
        print('=== %d hits<30: %d · <11px: %d · orphan: %d · contrast: %d' % (w, len(hits), len(small), len(orph), len(contr)), flush=True)
        for x in hits[:60]: print('  HIT', json.dumps(x, ensure_ascii=False))
        for x in small[:40]: print('  SMALL', json.dumps(x, ensure_ascii=False))
        for x in orph[:40]: print('  ORPH', json.dumps(x, ensure_ascii=False))
        for x in contr[:40]: print('  CONTR', json.dumps(x, ensure_ascii=False))
        ctx.close()
    br.close()
pathlib.Path('/workspace/tmp/v3203_probe/audit.json').write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding='utf-8')
print('done')

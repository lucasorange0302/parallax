#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.205 실서버 — 겹침 창 10종 안쪽 실측: 대비(일반·레드) · 실제 누름 크기 · 잘림 · 작은 글자."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/tmp/v3206'); OUT.mkdir(parents=True, exist_ok=True)

JS = r"""(opts) => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const dlg = [...document.querySelectorAll('[role=dialog][aria-modal="true"]')].filter(e => {
    if (e.closest('[hidden]')) return false;
    const r = e.getBoundingClientRect(); if (r.width < 10 || r.height < 10) return false;
    const cs = getComputedStyle(e); return cs.visibility !== 'hidden' && cs.display !== 'none' && +cs.opacity > 0.05;
  }).pop();
  if (!dlg) return JSON.stringify({none: true});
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
  const out = {id: dlg.id || (dlg.className || '').toString().slice(0, 30), contrast: [], tiny: [], hit: [], small: [], broken: [], over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)};
  const w = document.createTreeWalker(dlg, NodeFilter.SHOW_TEXT); let t; const seen = new Set();
  while ((t = w.nextNode())) {
    const txt = (t.nodeValue || '').trim(); if (!txt) continue;
    const el = t.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('[aria-hidden="true"]')) continue;
    if (el.closest('button:disabled')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    if (cs.webkitTextFillColor === 'rgba(0, 0, 0, 0)' || cs.color === 'rgba(0, 0, 0, 0)') continue;
    let op = 1, n = el; while (n && n !== document.documentElement) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) continue; seen.add(el);
    const col = parse(cs.color); if (!col) continue;
    const base = baseOf(el); if (!base) continue;
    const fg = col.a < 1 ? mix(col, base) : col;
    const cr = ratio(fg, base);
    const fs = parseFloat(cs.fontSize); const fw = +cs.fontWeight || 400;
    const need = (fs >= 24 || (fs >= 18.66 && fw >= 700)) ? 3.0 : 4.5;
    if (cr < need) out.contrast.push({cr: Math.round(cr * 100) / 100, need, fs: Math.round(fs * 10) / 10, cls: (el.className || el.tagName).toString().slice(0, 36), t: txt.slice(0, 30)});
    if (fs < 10) out.small.push({fs: Math.round(fs * 100) / 100, cls: (el.className || el.tagName).toString().slice(0, 30), t: txt.slice(0, 24)});
  }
  dlg.querySelectorAll('button, a, [role=button], summary, input, select, textarea').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (el.matches('input[type=checkbox], input[type=radio]') && el.closest('label')) return;
    el.scrollIntoView({block: 'center', behavior: 'instant'});
    const rr = el.getBoundingClientRect(); const cx = rr.left + rr.width / 2, cy = rr.top + rr.height / 2;
    const okp = x => !!x && (x === el || el.contains(x));
    let top = cy, bot = cy;
    for (let y = cy - 0.5; y > rr.top - 20; y -= 0.5) { if (okp(document.elementFromPoint(cx, y))) top = y; else break; }
    for (let y = cy + 0.5; y < rr.bottom + 20; y += 0.5) { if (okp(document.elementFromPoint(cx, y))) bot = y; else break; }
    let left = cx, right = cx;
    for (let x = cx - 0.5; x > rr.left - 20; x -= 0.5) { if (okp(document.elementFromPoint(x, cy))) left = x; else break; }
    for (let x = cx + 0.5; x < rr.right + 20; x += 0.5) { if (okp(document.elementFromPoint(x, cy))) right = x; else break; }
    const hh = Math.round(bot - top), ww = Math.round(right - left);
    const rec = {tag: el.tagName, cls: (el.className || '').toString().slice(0, 30), w: Math.round(rr.width), h: Math.round(rr.height), hitW: ww, hitH: hh, t: (el.innerText || el.getAttribute('aria-label') || el.getAttribute('title') || el.getAttribute('placeholder') || '').trim().replace(/\s+/g, ' ').slice(0, 22)};
    if (hh < 24 || ww < 24) out.hit.push(rec);
  });
  dlg.querySelectorAll('img').forEach(im => { const r = im.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return; if (im.complete && im.naturalWidth === 0) out.broken.push((im.getAttribute('src') || '').slice(0, 60)); });
  return JSON.stringify(out);
}"""

JOBS = [
    ('detail', 'today', 390, True, "() => { const e = document.querySelector('#heroTop3 .top3-item'); if (e) e.click(); }", 1500),
    ('detail', 'today', 1280, False, "() => { const e = document.querySelector('#heroTop3 .top3-item'); if (e) e.click(); }", 1500),
    ('license', 'manual', 390, True, "() => { const e = document.querySelector('#manual [data-lic-open]'); if (e) e.click(); }", 1000),
    ('license', 'manual', 1280, False, "() => { const e = document.querySelector('#manual [data-lic-open]'); if (e) e.click(); }", 1000),
    ('nightcard', 'today', 390, True, "() => { const e = document.querySelector('#btnNightCard'); if (e) e.click(); }", 1300),
    ('share', 'today', 390, True, "() => { window.OneulBam.shareCard(); }", 900),
    ('moremenu', 'today', 390, True, "() => { const e = document.querySelector('#btnMore'); if (e) e.click(); }", 600),
    ('moremenu', 'today', 1280, False, "() => { const e = document.querySelector('#btnMore'); if (e) e.click(); }", 600),
    ('auth', 'mypage', 390, True, "() => { const b = [...document.querySelectorAll('#mypage button, #mypage a')].find(x => /로그인/.test(x.innerText)); if (b) b.click(); }", 900),
    ('news', 'news', 390, True, "() => { const c = document.querySelector('.news-card'); if (c) c.click(); }", 1400),
    ('board', 'board', 390, True, "() => { const c = document.querySelector('.bd-post, .board-post, [data-bd-id], article'); if (c) c.click(); }", 1200),
    ('mysky', 'mysky', 390, True, "() => { const c = document.querySelector('.ms-card, .ms-item, [data-ms-id], .photo-card'); if (c) c.click(); }", 1200),
]

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for name, state, w, mob, openjs, wait in JOBS:
        for mode in ['normal', 'red']:
            ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#' + state, viewport=(w, 844 if mob else 800), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.add_style_tag(content='html{scroll-behavior:auto!important}')
            pg.wait_for_timeout(1600)
            if name == 'news':
                try: pg.wait_for_selector('.news-card', timeout=9000)
                except Exception: pass
                pg.wait_for_timeout(500)
            pg.evaluate(openjs)
            pg.wait_for_timeout(wait)
            if mode == 'red':
                pg.evaluate("() => document.body.classList.add('red')"); pg.wait_for_timeout(250)
            d = json.loads(pg.evaluate(JS, {}))
            res['%s_%d_%s' % (name, w, mode)] = {'d': d, 'errs': errs[:2]}
            if mode == 'normal':
                print('%-9s %4d | %s | contrast %d · hit<24 %d · small<10 %d · over %d' % (
                    name, w, d.get('id', 'NONE'), len(d.get('contrast', [])), len(d.get('hit', [])), len(d.get('small', [])), d.get('over', -1)), flush=True)
                for c in d.get('contrast', [])[:8]: print('    C %.2f/%.1f %.1fpx .%s %s' % (c['cr'], c['need'], c['fs'], c['cls'], c['t']), flush=True)
                for h in d.get('hit', [])[:8]: print('    H %s.%s box %dx%d hit %dx%d :: %s' % (h['tag'], h['cls'], h['w'], h['h'], h['hitW'], h['hitH'], h['t']), flush=True)
                for s in d.get('small', [])[:5]: print('    S %.2fpx .%s %s' % (s['fs'], s['cls'], s['t']), flush=True)
            else:
                print('   [red] contrast %d · hit<24 %d · small<10 %d' % (len(d.get('contrast', [])), len(d.get('hit', [])), len(d.get('small', []))), flush=True)
                for c in d.get('contrast', [])[:8]: print('    CR %.2f/%.1f %.1fpx .%s %s' % (c['cr'], c['need'], c['fs'], c['cls'], c['t']), flush=True)
            ctx.close()
    br.close()
(OUT / 'modal_probe.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE')

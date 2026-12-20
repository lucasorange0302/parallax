#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.205 실서버 — 20화면 안쪽 조작 상태(패널·탭·펼침) 실측: 대비 · 누름 크기 · 넘침 · 작은 글자."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/tmp/v3206')

JS = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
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
  const isVis = e => { if (e.closest('[hidden]') || e.closest('[aria-hidden="true"]')) return false;
    const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false;
    const cs = getComputedStyle(e); return cs.visibility !== 'hidden' && cs.display !== 'none' && +cs.opacity > 0.05; };
  const out = {contrast: [], hit: [], small: [], clip: [], over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)};
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let t; const seen = new Set();
  while ((t = w.nextNode())) {
    const txt = (t.nodeValue || '').trim(); if (!txt) continue;
    const el = t.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('[aria-hidden="true"]') || el.closest('button:disabled')) continue;
    if (!isVis(el)) continue;
    const cs = getComputedStyle(el);
    if (cs.webkitTextFillColor === 'rgba(0, 0, 0, 0)' || cs.color === 'rgba(0, 0, 0, 0)') continue;
    let op = 1, n = el; while (n && n !== document.documentElement) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) continue; seen.add(el);
    const col = parse(cs.color); if (!col) continue;
    const base = baseOf(el); if (!base) continue;
    const fg = col.a < 1 ? mix(col, base) : col; const cr = ratio(fg, base);
    const fs = parseFloat(cs.fontSize); const fw = +cs.fontWeight || 400;
    const need = (fs >= 24 || (fs >= 18.66 && fw >= 700)) ? 3.0 : 4.5;
    if (cr < need) out.contrast.push({cr: Math.round(cr * 100) / 100, need, fs: Math.round(fs * 10) / 10, cls: (el.className || el.tagName).toString().slice(0, 34), t: txt.slice(0, 28)});
    if (fs < 10) out.small.push({fs: Math.round(fs * 100) / 100, cls: (el.className || el.tagName).toString().slice(0, 30), t: txt.slice(0, 22)});
    if (el.children.length === 0 && el.scrollWidth > el.clientWidth + 1 && (cs.overflowX === 'hidden' || cs.overflowX === 'clip') && cs.textOverflow !== 'ellipsis')
      out.clip.push({cls: (el.className || el.tagName).toString().slice(0, 30), t: txt.slice(0, 22), sw: el.scrollWidth, cw: el.clientWidth});
  }
  document.querySelectorAll('button, a[href], [role=button], summary, input, select, textarea').forEach(el => {
    if (!isVis(el)) return;
    if (el.matches('input[type=checkbox], input[type=radio]') && el.closest('label')) return;
    const rr = el.getBoundingClientRect();
    if (rr.bottom < 0 || rr.top > innerHeight) return;
    const cx = rr.left + rr.width / 2, cy = rr.top + rr.height / 2;
    const okp = x => !!x && (x === el || el.contains(x));
    let top = cy, bot = cy;
    for (let y = cy - 0.5; y > rr.top - 20; y -= 0.5) { if (okp(document.elementFromPoint(cx, y))) top = y; else break; }
    for (let y = cy + 0.5; y < rr.bottom + 20; y += 0.5) { if (okp(document.elementFromPoint(cx, y))) bot = y; else break; }
    let left = cx, right = cx;
    for (let x = cx - 0.5; x > rr.left - 20; x -= 0.5) { if (okp(document.elementFromPoint(x, cy))) left = x; else break; }
    for (let x = cx + 0.5; x < rr.right + 20; x += 0.5) { if (okp(document.elementFromPoint(x, cy))) right = x; else break; }
    const hh = Math.round(bot - top), ww = Math.round(right - left);
    if (hh > 0 && (hh < 24 || ww < 24)) out.hit.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 30), w: Math.round(rr.width), h: Math.round(rr.height), hitW: ww, hitH: hh, t: (el.innerText || el.getAttribute('aria-label') || el.getAttribute('title') || '').trim().replace(/\s+/g, ' ').slice(0, 20)});
  });
  return JSON.stringify(out);
}"""

def click(sel):
    return "() => { const e = document.querySelector(%s); if (e) e.click(); }" % json.dumps(sel)

JOBS = [
    ('today_custom', 'today', click('#btnCustom'), 500),
    ('today_preset_weekend', 'today', "() => { const b = [...document.querySelectorAll('#heroPresets button, .preset-row button, .qa-btn')].find(x => /이번 주말/.test(x.innerText)); if (b) b.click(); }", 1800),
    ('live_time', 'live', click('#liveTimeBtn'), 600),
    ('live_find', 'live', "() => { const b = document.querySelector('#liveFindBtn'); if (b) b.click(); const q = document.querySelector('#liveFindQ'); if (q) { q.value = '목성'; q.dispatchEvent(new Event('input', {bubbles: true})); } }", 800),
    ('live_tools', 'live', click('#liveToolsBtn'), 600),
    ('live_fav', 'live', click('#liveFavBtn'), 600),
    ('calendar_day', 'calendar', "() => { const c = document.querySelector('#skyCalPanel .skc-grid button, #skyCalPanel button.skc-day, #skyCalPanel [data-d]'); if (c) c.click(); else { const b = document.querySelectorAll('#skyCalPanel button'); if (b.length > 5) b[5].click(); } }", 700),
    ('sites_card', 'sites', "() => { const c = document.querySelector('#sites .site-card'); if (c) c.click(); }", 800),
    ('catalog_search', 'catalog', "() => { const q = document.querySelector('#catSearch, #catalog input[type=search], #catalog input[type=text]'); if (q) { q.value = '달'; q.dispatchEvent(new Event('input', {bubbles: true})); } }", 800),
    ('catalog_quiz', 'catalog', click('#tabQuiz'), 900),
    ('catalog_const', 'catalog', click('#tabConst'), 900),
    ('glossary_term', 'glossary', "() => { const c = document.querySelector('#glossaryPanel [data-term], #glossaryPanel .gl-card, #glossaryPanel details, #glossaryPanel button'); if (c) c.click(); }", 700),
    ('notices_open', 'notices', "() => { const c = document.querySelector('#ntList .nt-card'); if (c) c.click(); }", 700),
    ('learn_qna', 'learn', "() => { const t = document.querySelector('[data-learn-tab=qna]'); if (t) t.click(); }", 800),
    ('learn_lab', 'learn', "() => { const t = document.querySelector('[data-learn-tab=lab]'); if (t) t.click(); }", 900),
    ('records_expand', 'records', "() => { const c = document.querySelector('#recList .rec-card'); if (c) c.click(); }", 700),
    ('lab_optics', 'lab', "() => { const t = document.querySelector('.lab-tab[data-tab=optics]'); if (t) t.click(); }", 600),
    ('lab_fov', 'lab', "() => { const t = document.querySelector('.lab-tab[data-tab=fov]'); if (t) t.click(); }", 900),
    ('manual_ops', 'manual', "() => { const d = document.querySelector('#manual details'); if (d) d.open = true; }", 500),
    ('sitefind', 'today', "() => { const b = document.querySelector('#btnMore'); if (b) b.click(); const q = document.querySelector('#siteFind'); if (q) { q.value = '구름'; q.dispatchEvent(new Event('input', {bubbles: true})); } }", 700),
    ('feed_search', 'board', "() => { const q = document.querySelector('#bdSearch, #board input[type=search]'); if (q) { q.value = '별'; q.dispatchEvent(new Event('input', {bubbles: true})); } }", 600),
]
res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for name, state, actjs, wait in JOBS:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#' + state, viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        if state in ('live', 'sites', 'news', 'spacearchive'):
            pg.wait_for_timeout(700)
        pg.evaluate(actjs); pg.wait_for_timeout(wait)
        d = json.loads(pg.evaluate(JS))
        d['errs'] = errs[:2]
        res[name] = d
        print('%-18s C %2d H %2d S %2d clip %d over %d err %d' % (name, len(d['contrast']), len(d['hit']), len(d['small']), len(d['clip']), d['over'], len(d['errs'])), flush=True)
        for c in d['contrast'][:5]: print('    C %.2f/%.1f %.1fpx .%s :: %s' % (c['cr'], c['need'], c['fs'], c['cls'], c['t']), flush=True)
        for h in d['hit'][:5]: print('    H %s.%s box %dx%d hit %dx%d :: %s' % (h['tag'], h['cls'], h['w'], h['h'], h['hitW'], h['hitH'], h['t']), flush=True)
        for s in d['small'][:4]: print('    S %.2fpx .%s :: %s' % (s['fs'], s['cls'], s['t']), flush=True)
        for c in d['clip'][:4]: print('    X .%s %s sw%d cw%d' % (c['cls'], c['t'], c['sw'], c['cw']), flush=True)
        ctx.close()
    br.close()
(OUT / 'states_probe.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE')

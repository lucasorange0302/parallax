#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.223 before 실측 — 21시 회차(v3.224) 수정 전: 20화면 × 5기기 스윕 · 대비(일반·레드) · 「오늘 밤」 작은 글자/누름 표적/겹침."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
MODE = sys.argv[3] if len(sys.argv) > 3 else 'all'   # sweep | contrast | today | all
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3224')
OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']
OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"
BROKEN = "() => [...document.querySelectorAll('img')].filter(i => i.complete && i.naturalWidth === 0 && i.getAttribute('src')).length"

CONTRAST = r"""() => {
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
  const low = [];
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
    if (el.closest('.grad')) continue;
    const fs = parseFloat(cs.fontSize), fw = parseInt(cs.fontWeight, 10) || 400;
    const col = parse(cs.color); if (!col) continue;
    const bg = bgOf(el); const fg = col.a < 1 ? mix(col, bg) : col;
    const cr = ratio(fg, bg);
    const large = fs >= 18.66 || (fs >= 14 && fw >= 700);
    const need = large ? 3.0 : 4.5;
    if (cr < need - 0.02) low.push({t: t.slice(0, 26), cr: +cr.toFixed(2), cls: (el.className || '').toString().slice(0, 30)});
  }
  return JSON.stringify(low);
}"""

SMALL = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  for (const el of document.querySelectorAll('section[data-view] *')) {
    if (!vis.some(v => v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    if (el.children.length) continue;
    const t = (el.innerText || '').trim(); if (!t) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const fs = parseFloat(cs.fontSize); if (fs > 0 && fs < 11) out.push({fs: Math.round(fs*10)/10, cls: (el.className||el.tagName).toString().slice(0,28), tag: el.tagName, t: t.slice(0,18)});
  }
  const by = {};
  out.forEach(x => { const k = x.fs + '|' + x.cls; by[k] = (by[k] || 0) + 1; });
  return JSON.stringify({n: out.length, ex: out.slice(0, 12), by});
}"""

TARGETS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  for (const el of document.querySelectorAll('button, a[href], [role="button"], input, select, summary')) {
    if (!vis.some(v => v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    if (r.width < 44 || r.height < 44) out.push({t: (el.innerText || el.id || el.className || '').trim().slice(0, 16), cls: (el.className || '').toString().slice(0, 26),
      w: Math.round(r.width), h: Math.round(r.height)});
  }
  return JSON.stringify({n: out.length, ex: out.slice(0, 30)});
}"""

# 「오늘 밤」 화면 겹침/넘침 — 안 보이는 것 빼고 글자 조각(잎)끼리 겹치는지
OVERLAP = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  const leaves = [];
  for (const el of vis.querySelectorAll('*')) {
    if (el.closest('[hidden]')) continue;
    if (el.children.length) continue;
    const t = (el.innerText || '').trim(); if (!t) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    leaves.push({el, r, t: t.slice(0, 14), cls: (el.className || el.tagName).toString().slice(0, 22)});
  }
  const hits = [];
  for (let i = 0; i < leaves.length; i++) for (let j = i + 1; j < leaves.length; j++) {
    const a = leaves[i], b = leaves[j];
    if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
    const ix = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
    const iy = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
    if (ix > 3 && iy > 3) {
      const area = ix * iy; const small = Math.min(a.r.width * a.r.height, b.r.width * b.r.height);
      if (area > small * 0.28) hits.push([a.cls + ':' + a.t, b.cls + ':' + b.t, Math.round(area)]);
    }
  }
  const clip = [];
  for (const el of vis.querySelectorAll('*')) {
    if (el.closest('[hidden]')) continue;
    if (el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0 && getComputedStyle(el).overflowX !== 'auto' && getComputedStyle(el).overflowX !== 'scroll')
      clip.push({cls: (el.className || el.tagName).toString().slice(0, 26), sw: el.scrollWidth, cw: el.clientWidth, t: (el.innerText||'').trim().slice(0, 14)});
  }
  return JSON.stringify({overlap: hits.slice(0, 12), clip: clip.slice(0, 12), over: Math.max(0, document.documentElement.scrollWidth - innerWidth)});
}"""

CCS = r"""() => {
  const sc = [...document.querySelectorAll('button.cc-sc')].filter(e => e.getClientRects().length && !e.closest('[hidden]'));
  const sizes = [...new Set(sc.map(e => { const r = e.getBoundingClientRect(); return Math.round(r.width) + 'x' + Math.round(r.height); }))];
  const fs = sc.length ? parseFloat(getComputedStyle(sc[0]).fontSize) : null;
  const note = document.querySelector('.cc-score-note');
  const all = document.querySelector('.cc-sc-all');
  const nr = note ? note.getBoundingClientRect() : null, ar = all ? all.getBoundingClientRect() : null;
  return JSON.stringify({n: sc.length, sizes, fs, noteFs: note ? parseFloat(getComputedStyle(note).fontSize) : null,
    noteH: nr ? Math.round(nr.height) : null, all: all ? {w: Math.round(ar.width), h: Math.round(ar.height), fs: parseFloat(getComputedStyle(all).fontSize)} : null});
}"""

jf = OUT / ('measure_%s.json' % TAG)
out = json.loads(jf.read_text(encoding='utf-8')) if (MODE != 'all' and jf.exists()) else {'base': BASE, 'sweep': {}, 'contrast': {}, 'today': {}, 'red': {}}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])

    # 1) 20화면 × 5기기 — 넘침·콘솔·깨진 그림
    for w, h, mob in ([(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)] if MODE in ('sweep', 'all') else []):
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in STATES:
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 950)
            ov = pg.evaluate(OVER)
            brk = pg.evaluate(BROKEN)
            if ov or errs or brk:
                out['sweep'].setdefault('%dx%d' % (w, h), []).append({'st': st, 'over': ov, 'broken': brk, 'errs': errs[:1]})
        ctx.close()

    # 2) 대비 — 390 일반·레드, 주요 화면
    for red in ((False, True) if MODE in ('contrast', 'all') else ()):
        init = "try{localStorage.setItem('ob.red','1');}catch(e){}" if red else ""
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True, init_extra=init)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        lows = {}
        for st in ['today', 'live', 'calendar', 'catalog', 'manual', 'sites']:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(900 if st not in ('live', 'catalog', 'sites') else 1100)
            lows[st] = json.loads(pg.evaluate(CONTRAST))
        out['contrast']['red' if red else 'normal'] = {k: len(v) for k, v in lows.items()}
        out['contrast']['items_' + ('red' if red else 'normal')] = {k: v[:4] for k, v in lows.items() if v}
        ctx.close()

    # 3) 「오늘 밤」 390·360·768 — 작은 글자·누름 표적·겹침·.cc-sc
    for w, h, mob in ([(390, 844, True), (360, 800, True), (768, 1024, False), (1280, 800, False)] if MODE in ('today', 'all') else []):
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        key = '%d' % w
        out['today'][key] = {
            'small': json.loads(pg.evaluate(SMALL)),
            'targets': json.loads(pg.evaluate(TARGETS)),
            'overlap': json.loads(pg.evaluate(OVERLAP)),
            'ccs': json.loads(pg.evaluate(CCS)),
            'errs': errs[:2],
        }
        if w == 390:
            pg.screenshot(path=str(OUT / ('before_%s_today_390.png' % TAG)))
            # scroll to cloud chart
            pg.evaluate("()=>{ const e=document.querySelector('.cc-scores'); if(e) e.scrollIntoView({block:'center'}); }")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / ('before_%s_cc_390.png' % TAG)))
        if w == 360:
            pg.screenshot(path=str(OUT / ('before_%s_today_360.png' % TAG)))
        ctx.close()
    # 390 레드 today small
    if MODE in ('today', 'all'):
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                    init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        out['red']['today_390'] = {'small': json.loads(pg.evaluate(SMALL)), 'ccs': json.loads(pg.evaluate(CCS))}
        ctx.close()
    br.close()
if SRV:
    SRV.shutdown()
(OUT / ('measure_%s.json' % TAG)).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
print('===', TAG, MODE, BASE)
print('sweep issues:', json.dumps(out['sweep'], ensure_ascii=False)[:600] or 'none')
if out['contrast']:
    print('contrast:', json.dumps(out['contrast'].get('normal', {}), ensure_ascii=False), json.dumps(out['contrast'].get('red', {}), ensure_ascii=False))
    print('contrast items:', json.dumps(out['contrast'].get('items_normal', {}), ensure_ascii=False)[:400], json.dumps(out['contrast'].get('items_red', {}), ensure_ascii=False)[:400])
for k, v in out['today'].items():
    s = v['small']; t = v['targets']; o = v['overlap']; c = v['ccs']
    print('--', k, 'small', s['n'], 'targets', t['n'], 'overlap', len(o['overlap']), 'clip', len(o['clip']), 'over', o['over'], 'ccs', json.dumps(c, ensure_ascii=False))
    print('   smallBy:', json.dumps(s['by'], ensure_ascii=False)[:600])
    print('   overlap ex:', json.dumps(o['overlap'][:4], ensure_ascii=False), 'clip ex:', json.dumps(o['clip'][:4], ensure_ascii=False))
    print('   targets ex:', json.dumps(t['ex'][:14], ensure_ascii=False)[:600])
print('red today small', out['red'].get('today_390', {}).get('small', {}).get('n'), 'ccs', json.dumps(out['red'].get('today_390', {}).get('ccs'), ensure_ascii=False))

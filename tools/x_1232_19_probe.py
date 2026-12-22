#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.228 before 실측 — 02시 회차(v3.228) 수정 전: 20화면 × 5기기 스윕 · 전 화면 작은 글자/누름 표적 · 대비(일반·레드).

  python3 tools/x_1228_08_probe.py https://parallax-kr.vercel.app before all
  python3 tools/x_1228_08_probe.py local after_local all
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
MODE = sys.argv[3] if len(sys.argv) > 3 else 'all'   # sweep | fonts | contrast | all
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3232')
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
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const fs = parseFloat(cs.fontSize); if (fs > 0 && fs < 11) out.push({fs: Math.round(fs*10)/10, cls: (el.className || el.tagName).toString().slice(0, 28), tag: el.tagName, t: t.slice(0, 18)});
  }
  const by = {};
  out.forEach(x => { const k = x.fs + '|' + x.cls; by[k] = (by[k] || 0) + 1; });
  return JSON.stringify({n: out.length, ex: out.slice(0, 14), by});
}"""

# 누름 표적: 보이는 상호작용 요소의 사각형과 ±19px hit test (스크롤해 화면 안에서 판정 · pseudo ::after 포함)
TARGETS = r"""async () => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const cand = [];
  for (const el of document.querySelectorAll('button, a[href], [role="button"], input, select, summary, [onclick], [tabindex]')) {
    if (!vis.some(v => v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    if (r.width >= 44 && r.height >= 44) continue;
    cand.push(el);
  }
  const out = [];
  for (const el of cand) {
    el.scrollIntoView({ block: 'center', inline: 'nearest', behavior: 'instant' });
    await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
    const r = el.getBoundingClientRect();
    const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    const ref = el;
    const hit = (dx, dy) => { const e = document.elementFromPoint(cx + dx, cy + dy); return !!e && (e === ref || ref.contains(e) || e.contains(ref) || (e.closest && e.closest('label') === ref.closest('label'))); };
    const h = { l: hit(-19, 0), r: hit(19, 0), t: hit(0, -19), b: hit(0, 19) };
    out.push({t: String(el.innerText || el.id || el.getAttribute('aria-label') || el.getAttribute('title') || '').trim().slice(0, 18),
      cls: String(el.className || el.tagName).slice(0, 26), tag: el.tagName, w: Math.round(r.width), h: Math.round(r.height),
      hit44: !!(h.l && h.r && h.t && h.b)});
  }
  window.scrollTo(0, 0);
  return JSON.stringify({n: out.length, no44: out.filter(x => !x.hit44).length, ex: out.filter(x => !x.hit44).slice(0, 60), all: out.filter(x => !x.hit44).length});
}"""

CLIP = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  const clip = [];
  for (const el of vis.querySelectorAll('*')) {
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0 && cs.overflowX !== 'auto' && cs.overflowX !== 'scroll')
      clip.push({cls: (el.className || el.tagName).toString().slice(0, 26), sw: el.scrollWidth, cw: el.clientWidth, t: (el.innerText||'').trim().slice(0, 14)});
  }
  return JSON.stringify(clip.slice(0, 12));
}"""

jf = OUT / ('probe_%s.json' % TAG)
out = json.loads(jf.read_text(encoding='utf-8')) if (MODE != 'all' and jf.exists()) else {
    'base': BASE, 'sweep': {}, 'contrast': {}, 'fonts': {}, 'targets': {}, 'clip': {}}

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])

    # 1) 20화면 × 5기기 — 넘침·콘솔·깨진 그림
    if MODE in ('sweep', 'all'):
        for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
            ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1400)
            for st in STATES:
                errs.clear()
                pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
                pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 950)
                ov = pg.evaluate(OVER); brk = pg.evaluate(BROKEN)
                if ov or errs or (brk and st != 'news'):
                    out['sweep'].setdefault('%dx%d' % (w, h), []).append({'st': st, 'over': ov, 'broken': brk, 'errs': errs[:1]})
            ctx.close()

    # 2) 전 화면 작은 글자(<11px) · 작은 누름 표적 — 390 · 1280
    if MODE in ('fonts', 'all'):
        for w, h, mob in [(390, 844, True), (768, 1024, False), (1280, 800, False)]:
            ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1600)
            fs, tg, cl = {}, {}, {}
            for st in STATES:
                pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
                pg.wait_for_timeout(800 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 1000)
                s = json.loads(pg.evaluate(SMALL)); t = json.loads(pg.evaluate(TARGETS))
                c = json.loads(pg.evaluate(CLIP))
                if s['n']: fs[st] = s
                if t['n']: tg[st] = t
                if c: cl[st] = c
            out['fonts']['%d' % w] = fs
            out['targets']['%d' % w] = tg
            out['clip']['%d' % w] = cl
            ctx.close()

    # 390 레드라이트 — 작은 글자·누름 표적 요약
    if MODE in ('fonts', 'all'):
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                    init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        fsr, tgr = {}, {}
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 900)
            s = json.loads(pg.evaluate(SMALL)); t = json.loads(pg.evaluate(TARGETS))
            if s['n']: fsr[st] = s['n']
            if t['n']: tgr[st] = t['n']
        out['fonts']['390red'] = fsr
        out['targets']['390red'] = tgr
        ctx.close()

    # 3) 대비 — 390 일반·레드, 주요 화면
    if MODE in ('contrast', 'all'):
        for red in (False, True):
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
            out['contrast']['items_' + ('red' if red else 'normal')] = {k: v[:6] for k, v in lows.items() if v}
            ctx.close()
    br.close()
if SRV:
    SRV.shutdown()

(OUT / ('probe_%s.json' % TAG)).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
print('===', TAG, MODE, BASE)
print('sweep:', json.dumps(out['sweep'], ensure_ascii=False)[:900] or 'none')
print('contrast:', json.dumps({k: v for k, v in out['contrast'].items() if not k.startswith('items')}, ensure_ascii=False))
print('contrast items:', json.dumps({k: v for k, v in out['contrast'].items() if k.startswith('items')}, ensure_ascii=False)[:800])
for wk in ('390', '768', '1280', '390red'):
    fs = out['fonts'].get(wk, {})
    if wk == '390red':
        print('fonts', wk, json.dumps(fs, ensure_ascii=False)[:600]); continue
    print('-- fonts', wk)
    for st, v in fs.items():
        print('  ', st, v['n'], json.dumps(v['by'], ensure_ascii=False)[:420])
for wk in ('390', '768', '1280', '390red'):
    tg = out['targets'].get(wk, {})
    if wk == '390red':
        print('targets', wk, json.dumps(tg, ensure_ascii=False)[:400]); continue
    print('-- targets', wk)
    for st, v in tg.items():
        ex = [x for x in v['ex'] if not x['hit44']][:10]
        print('  ', st, 'n', v['n'], 'no44', v['no44'], json.dumps(ex, ensure_ascii=False)[:600])
for wk, cl in out['clip'].items():
    print('-- clip', wk, json.dumps(cl, ensure_ascii=False)[:700])

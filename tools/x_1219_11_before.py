#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.200 11시 사전 점검 — 실서버(v3.198) 20화면 × 5기기 전수 + 레드라이트 + 대비 + 상세/모달."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3200'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

SWEEP = r"""() => {
  const de = document.documentElement;
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  const out = {over: Math.max(0, de.scrollWidth - de.clientWidth), clip: [], broken: [], badlink: [], tiny: []};
  if (!vis) return JSON.stringify(out);
  document.querySelectorAll('img').forEach(im => {
    const r = im.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) return;
    if (im.closest('[hidden]')) return;
    if (im.complete && im.naturalWidth === 0) out.broken.push((im.getAttribute('src') || '').slice(0, 70));
  });
  vis.querySelectorAll('*').forEach(el => {
    if (el.closest('[hidden]') || el.closest('svg')) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
    if (el.children.length === 0 && el.innerText && el.innerText.trim()) {
      if (el.scrollWidth > el.clientWidth + 1 && (cs.overflowX === 'hidden' || cs.overflowX === 'clip' || cs.textOverflow === 'ellipsis')) {
        const inScroll = (() => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) { const pcs = getComputedStyle(p); if ((pcs.overflowX === 'auto' || pcs.overflowX === 'scroll') && p.scrollWidth > p.clientWidth + 1) return true; } return false; })();
        if (!inScroll && !(cs.textOverflow === 'ellipsis')) out.clip.push({cls: (el.className || '').toString().slice(0, 30), t: el.innerText.trim().slice(0, 24), sw: el.scrollWidth, cw: el.clientWidth});
      }
    }
    if (el.matches('button, a, [role=button], summary, input, select, textarea')) {
      if (r.width < 24 || r.height < 24) out.tiny.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 30), w: Math.round(r.width), h: Math.round(r.height), t: (el.innerText || el.getAttribute('aria-label') || '').trim().slice(0, 18)});
    }
    if (el.tagName === 'A' && el.hasAttribute('href')) {
      const h = el.getAttribute('href').trim();
      if (h && h.startsWith('#') && h.length > 1 && !document.querySelector(h)) out.badlink.push(h);
    }
  });
  return JSON.stringify(out);
}"""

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
    let op = 1, n = el; while (n && n !== document.documentElement) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) continue;
    seen.add(el);
    const col = parse(cs.color); if (!col) continue;
    const base = baseOf(el);
    const fg = col.a < 1 ? mix(col, base) : col;
    const cr = ratio(fg, base);
    const fs = parseFloat(cs.fontSize); const fw = +cs.fontWeight || 400;
    const large = fs >= 24 || (fs >= 18.66 && fw >= 700);
    const need = large ? 3.0 : 4.5;
    if (cr < need) out.push({cr: Math.round(cr * 100) / 100, need, fs: Math.round(fs * 10) / 10, cls: (el.className || el.tagName).toString().slice(0, 36), t: txt.slice(0, 30)});
  }
  return JSON.stringify(out);
}"""

report = {'base': BASE, 'sweep': {}, 'problems': [], 'red': {}, 'contrast': {}, 'modals': []}

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        probs = []
        for st in STATES:
            errs.clear()
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1300)
            d = json.loads(pg.evaluate(SWEEP))
            n = d['over'] + len(d['clip']) + len(d['broken']) + len(d['badlink']) + len(d['tiny']) + len(errs)
            if n:
                probs.append({'st': st, 'over': d['over'], 'clip': d['clip'][:3], 'broken': d['broken'][:3],
                              'badlink': d['badlink'][:3], 'tiny': d['tiny'][:3], 'errs': errs[:2]})
        report['sweep']['%dx%d' % (w, h)] = {'problems': len(probs), 'detail': probs}
        report['problems'].append((w, h, len(probs)))
        print('SWEEP %dx%d — problems %d' % (w, h, len(probs)), flush=True)
        for x in probs[:4]: print('   ', json.dumps(x, ensure_ascii=False)[:400])
        errs.clear()
        ctx.close()

    # redlight 390 20 screens
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    red = pg.evaluate("() => document.body.classList.contains('red')")
    probs = []
    for st in STATES:
        errs.clear()
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1200)
        d = json.loads(pg.evaluate(SWEEP))
        if d['over'] or d['clip'] or d['broken'] or d['badlink'] or errs:
            probs.append({'st': st, 'over': d['over'], 'clip': d['clip'][:2], 'errs': errs[:2]})
    report['red'] = {'red': red, 'problems': len(probs), 'detail': probs[:5]}
    print('RED 390 red=%s problems %d' % (red, len(probs)), flush=True)
    ctx.close()

    # contrast 390 normal + red (aggregated)
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        for mode in ['normal', 'red']:
            pg.evaluate("m => document.body.classList.toggle('red', m === 'red')", mode)
            pg.wait_for_timeout(200)
            agg = {}
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(600)
                for r in json.loads(pg.evaluate(CONTRAST)):
                    k = (r['cls'], r['t'][:14], r['cr'], r['fs'])
                    if k not in agg: agg[k] = {**r, 'st': [st]}
                    elif st not in agg[k]['st']: agg[k]['st'].append(st)
            rows = sorted(agg.values(), key=lambda x: x['cr'])
            report['contrast']['%dx%d_%s' % (w, h, mode)] = len(rows)
            print('CONTRAST %dx%d %s — AA 미달 묶음 %d' % (w, h, mode, len(rows)), flush=True)
            for r in rows[:25]:
                print('   %.2f/%.1f %.1fpx .%s [%s] %s :: %s' % (r['cr'], r['need'], r['fs'], r['cls'], ','.join(r['st'][:3]), r['t'][:28] if 't' in r else '', r.get('t', '')), flush=True)
        ctx.close()

    # modals / details: catalog representative details, board post modal, notice item, glossary term
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    # open first catalog card
    try:
        pg.click('.cc-card, .cat-card, [data-open]')
        pg.wait_for_timeout(900)
        d = pg.evaluate("""() => { const m = document.querySelector('.modal:not([hidden]), dialog[open], .detail:not([hidden])');
          return JSON.stringify({open: !!m, over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
            txt: m ? m.innerText.slice(0, 200) : ''}); }""")
        report['modals'].append({'what': 'catalog detail', 'd': json.loads(d), 'errs': errs[:2]})
        print('MODAL catalog:', d[:300])
        pg.keyboard.press('Escape')
    except Exception as e:
        print('MODAL catalog err', str(e)[:120])
    ctx.close()
    br.close()

(OUT / 'before_sweep.json').write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE', OUT / 'before_sweep.json')

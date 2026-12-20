#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.210 후보 찾기 2 — 전환 없는 버튼 · 칩 aria-pressed · 가로 스크롤 띠 · 숫자 고정폭."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/tmp/v3210'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({noTrans: [], chips: [], scroll: [], nums: []});
  const out = {noTrans: [], chips: [], scroll: [], nums: []};
  const lbl = el => (el.id ? '#' + el.id : '') + (el.className ? '.' + (el.className.toString().split(/\s+/)[0] || '') : '') + ' <' + (el.innerText || el.getAttribute('aria-label') || '').trim().slice(0, 14).replace(/\s+/g, ' ') + '>';
  vis.querySelectorAll('button, a.btn, [role=button]').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 8 || r.height < 8) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') return;
    const dur = cs.transitionDuration.split(',').map(parseFloat);
    if (dur.every(d => d === 0)) out.noTrans.push({k: lbl(el), w: Math.round(r.width), h: Math.round(r.height)});
  });
  vis.querySelectorAll('.chip, [role=tab], .lv-chip, .fb-chip, .filter-chip, [data-filter], .mode-btn, .seg-btn').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 8 || r.height < 8) return;
    out.chips.push({k: lbl(el), role: el.getAttribute('role'), pressed: el.getAttribute('aria-pressed'), sel: el.getAttribute('aria-selected'), ti: el.getAttribute('tabindex')});
  });
  vis.querySelectorAll('*').forEach(el => {
    if (el.closest('[hidden]')) return;
    const cs = getComputedStyle(el);
    if ((cs.overflowX === 'auto' || cs.overflowX === 'scroll') && el.scrollWidth > el.clientWidth + 2) {
      const r = el.getBoundingClientRect(); if (r.width < 30) return;
      const mask = cs.maskImage || cs.webkitMaskImage || 'none';
      out.scroll.push({k: lbl(el), cls: (el.className||'').toString().slice(0,40), sw: el.scrollWidth, cw: el.clientWidth, mask: mask.slice(0, 30)});
    }
  });
  vis.querySelectorAll('*').forEach(el => {
    if (el.closest('[hidden]')) return;
    if (el.children.length > 0) return;
    const t = (el.innerText || '').trim();
    if (!t || t.length > 14) return;
    if (!/^[\d\s.,:+\-~°%<>:()]+$/.test(t) && !/^\d/.test(t)) return;
    if (!/\d/.test(t)) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden') return;
    if (cs.fontVariantNumeric === 'normal') out.nums.push({k: lbl(el), t: t.slice(0, 12)});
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
        agg = {'noTrans': {}, 'chips': {}, 'scroll': {}, 'nums': {}}
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1200)
            d = json.loads(pg.evaluate(JS))
            for key in agg:
                for x in d[key]:
                    k = x['k'] if key != 'chips' else x['k'] + '|' + str(x.get('role')) + '|' + str(x.get('pressed')) + '|' + str(x.get('sel'))
                    if key == 'nums': k = x['k'] + '|' + x['t']
                    if k not in agg[key]: agg[key][k] = {**x, 'st': [st]}
                    elif st not in agg[key][k]['st']: agg[key][k]['st'].append(st)
        res['%dx%d' % (w, h)] = agg
        print('==== %dx%d noTrans=%d chips=%d scroll=%d nums=%d' % (w, h, len(agg['noTrans']), len(agg['chips']), len(agg['scroll']), len(agg['nums'])))
        print(' -- noTrans:')
        for x in sorted(agg['noTrans'].values(), key=lambda x: x['st'][0])[:45]:
            print('   ', x['st'][0], x['k'], x['w'], 'x', x['h'])
        print(' -- scroll strips:')
        for x in agg['scroll'].values():
            print('   ', x['st'][0], x['k'], x['sw'], '>', x['cw'], 'mask=', x['mask'])
        print(' -- chips without aria-pressed (non-tab):')
        for x in agg['chips'].values():
            if x.get('role') != 'tab' and x.get('pressed') is None:
                print('   ', x['st'][0], x)
        print(' -- nums normal (%d):' % len(agg['nums']))
        seen = set()
        for x in agg['nums'].values():
            key = x['k'].split(' ')[0]
            if key in seen: continue
            seen.add(key)
            print('   ', x['st'][0], x['k'], '|', x['t'])
        ctx.close()
    br.close()
(OUT / 'probe_ui.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')

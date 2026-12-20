#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.210 후보 찾기 — clickable non-semantic 요소 · 토글 스위치 접근성 · 힌트 문구 목록."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/tmp/v3210'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

FIND = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({ptr: [], sw: [], hint: []});
  const out = {ptr: [], sw: []};
  const okTags = new Set(['BUTTON', 'A', 'INPUT', 'SELECT', 'TEXTAREA', 'SUMMARY', 'OPTION', 'LABEL']);
  vis.querySelectorAll('*').forEach(el => {
    if (el.closest('[hidden]') || el.closest('svg')) return;
    const r = el.getBoundingClientRect(); if (r.width < 6 || r.height < 6) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') return;
    const role = el.getAttribute('role') || '';
    const ti = el.getAttribute('tabindex');
    const native = okTags.has(el.tagName) || /^(button|link|tab|slider|checkbox|switch|radio|combobox|option|menuitem)$/.test(role) || el.hasAttribute('onclick');
    if (cs.cursor === 'pointer' && !native && ti === null && !el.closest('button, a, label, summary, [role=button], [role=tab], [role=checkbox], [role=switch]')) {
      const hasHandler = typeof el.onclick === 'function' || el.hasAttribute('data-act') || el.hasAttribute('data-go') || el.matches('[data-close],[data-nc-close],[data-news-close],[data-dismiss]');
      if (hasHandler || el.children.length <= 3) out.ptr.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,36), t: (el.innerText||'').trim().slice(0,24), w: Math.round(r.width), h: Math.round(r.height)});
    }
    if (el.matches('input[type=checkbox], input[type=radio], [role=switch], [role=checkbox]')) {
      const lab = el.getAttribute('aria-label') || (el.id && document.querySelector('label[for="' + el.id + '"]') ? document.querySelector('label[for="' + el.id + '"]').innerText.trim() : '') || (el.closest('label') ? el.closest('label').innerText.trim() : '') || el.getAttribute('aria-labelledby') || '';
      out.sw.push({tag: el.tagName, type: el.type||role, id: el.id||null, cls: (el.className||'').toString().slice(0,26), label: lab.slice(0,30), ariaChecked: el.getAttribute('aria-checked'), ariaLabel: el.getAttribute('aria-label'), w: Math.round(r.width), h: Math.round(r.height)});
    }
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
        agg = {'ptr': {}, 'sw': {}}
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1200)
            d = json.loads(pg.evaluate(FIND))
            for x in d['ptr']:
                k = x['tag'] + '.' + x['cls'] + '|' + x['t'][:12]
                if k not in agg['ptr']: agg['ptr'][k] = {**x, 'st': [st]}
                elif st not in agg['ptr'][k]['st']: agg['ptr'][k]['st'].append(st)
            for x in d['sw']:
                k = x['tag'] + '|' + str(x['type']) + '|' + str(x['id']) + '|' + x['cls'] + '|' + x['label']
                if k not in agg['sw']: agg['sw'][k] = {**x, 'st': [st]}
                elif st not in agg['sw'][k]['st']: agg['sw'][k]['st'].append(st)
        res['%dx%d' % (w, h)] = agg
        print('== %dx%d ptr %d sw %d' % (w, h, len(agg['ptr']), len(agg['sw'])))
        for x in list(agg['ptr'].values())[:40]:
            print(' PT', json.dumps(x, ensure_ascii=False)[:200])
        for x in list(agg['sw'].values())[:30]:
            print(' SW', json.dumps(x, ensure_ascii=False)[:200])
        ctx.close()
    br.close()
(OUT / 'probe_semantics.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 실서버 사전 탐색 — 남은 UI·접근성·문구 후보 찾기."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

PROBE = r"""() => {
  const de = document.documentElement;
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  const out = {view: vis ? vis.id : '', over: Math.max(0, de.scrollWidth - de.clientWidth),
    noname: [], imgnoalt: [], smallfont: {}, headings: [], ids: {}, nolabel: [], pressed: [], longp: [], rawbtn: []};
  if (!vis) return JSON.stringify(out);
  const shown = el => { if (el.closest('[hidden]')) return false; const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false; const cs = getComputedStyle(el); return cs.display !== 'none' && cs.visibility !== 'hidden' && +cs.opacity > 0.05; };
  const name = el => (el.getAttribute('aria-label') || el.innerText || el.getAttribute('title') || '').replace(/\s+/g, ' ').trim();
  vis.querySelectorAll('button, a[href], [role=button], summary, input:not([type=hidden]), select, textarea').forEach(el => {
    if (!shown(el)) return;
    if (!name(el) && el.tagName !== 'INPUT' && el.tagName !== 'SELECT' && el.tagName !== 'TEXTAREA') out.noname.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 30), id: el.id});
    if ((el.tagName === 'INPUT' || el.tagName === 'SELECT' || el.tagName === 'TEXTAREA') && !name(el) && !el.getAttribute('placeholder') && !(el.labels && el.labels.length)) out.nolabel.push({tag: el.tagName, type: el.getAttribute('type'), cls: (el.className || '').toString().slice(0, 30), id: el.id});
    if (el.matches('button') && !(el.className || '').toString().trim() && !el.id) out.rawbtn.push({t: Array.from(name(el)).slice(0, 20).join('')});
  });
  vis.querySelectorAll('img').forEach(im => { if (!shown(im)) return; if (!im.hasAttribute('alt')) out.imgnoalt.push((im.getAttribute('src') || '').slice(0, 50)); });
  vis.querySelectorAll('h1,h2,h3,h4,h5,h6').forEach(h => { if (shown(h)) out.headings.push(h.tagName + ':' + Array.from((h.innerText || '').replace(/\s+/g, ' ').trim()).slice(0, 22).join('')); });
  vis.querySelectorAll('*').forEach(el => {
    if (!shown(el) || el.closest('svg')) return;
    if (el.children.length === 0 && el.innerText && el.innerText.trim()) {
      const cs = getComputedStyle(el); const fs = Math.round(parseFloat(cs.fontSize) * 10) / 10;
      if (fs < 11) { const k = fs + '|' + (el.className || el.tagName).toString().slice(0, 28); if (!out.smallfont[k]) out.smallfont[k] = {fs, cls: (el.className || el.tagName).toString().slice(0, 30), t: Array.from(el.innerText.trim()).slice(0, 18).join(''), n: 0}; out.smallfont[k].n++; }
    }
  });
  // 긴 안내 문단 후보
  vis.querySelectorAll('p, .hint, .note, .sub, .lead, [class*=note], [class*=hint], [class*=lead]').forEach(el => {
    if (!shown(el) || el.closest('button, a')) return;
    const t = (el.innerText || '').replace(/\s+/g, ' ').trim();
    if (t.length >= 95 && el.children.length <= 4) out.longp.push({cls: (el.className || el.tagName).toString().slice(0, 32), n: Array.from(t).length, t: Array.from(t).slice(0, 120).join('')});
  });
  return JSON.stringify(out);
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, dev in [(390, 844, True, '390'), (1280, 800, False, '1280')]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        agg = {'noname': {}, 'imgnoalt': {}, 'nolabel': {}, 'smallfont': {}, 'headings': {}, 'longp': {}, 'rawbtn': {}, 'over': []}
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(800 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1250)
            d = json.loads(pg.evaluate(PROBE))
            if d['over']: agg['over'].append([st, d['over']])
            for k in ('noname', 'imgnoalt', 'nolabel', 'rawbtn'):
                for x in d[k]:
                    kk = json.dumps(x, ensure_ascii=False, sort_keys=True)
                    agg[k][kk] = agg[k].get(kk, 0) + 1
            for k, v in d['smallfont'].items():
                if k not in agg['smallfont']: agg['smallfont'][k] = {**v, 'st': [st]}
                else:
                    agg['smallfont'][k]['n'] += v['n']
                    if st not in agg['smallfont'][k]['st']: agg['smallfont'][k]['st'].append(st)
            agg['headings'][st] = d['headings']
            for x in d['longp']:
                kk = x['t'][:40]
                if kk not in agg['longp']: agg['longp'][kk] = {**x, 'st': [st]}
                elif st not in agg['longp'][kk]['st']: agg['longp'][kk]['st'].append(st)
        out = pathlib.Path('/workspace/tools-out/v3218/probe_%s.json' % dev)
        out.write_text(json.dumps(agg, ensure_ascii=False, indent=1), encoding='utf-8')
        print('== DEV', dev, 'over', agg['over'])
        print('noname', list(agg['noname'].items())[:10])
        print('imgnoalt', list(agg['imgnoalt'].items())[:10])
        print('nolabel', list(agg['nolabel'].items())[:10])
        print('rawbtn', list(agg['rawbtn'].items())[:10])
        print('smallfont', len(agg['smallfont']))
        for k, v in sorted(agg['smallfont'].items(), key=lambda kv: kv[1]['fs'])[:25]:
            print('   %.1fpx x%d .%s [%s] %s' % (v['fs'], v['n'], v['cls'], ','.join(v['st'][:2]), v['t'][:16]))
        print('longp', len(agg['longp']))
        for k, v in sorted(agg['longp'].items(), key=lambda kv: -kv[1]['n'])[:40]:
            print('   %d .%s [%s] %s' % (v['n'], v['cls'], ','.join(v['st'][:2]), v['t'][:80]))
        print('headings sample', {k: v[:4] for k, v in list(agg['headings'].items())[:4]})
        ctx.close()
    br.close()

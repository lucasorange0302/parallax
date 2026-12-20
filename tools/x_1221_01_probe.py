#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.215 01시 후보 탐색 — 접근성 이름·라벨·탭 연결·작은 누름면(24~44)·11px 아래 글자·화면 전환·모달."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

AUDIT = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  const out = {noname: [], imgNoAlt: [], unlabeled: [], tabs: [], small: [], tinyText: []};
  if (!vis) return JSON.stringify(out);
  const shown = el => { if (!el || el.closest('[hidden]')) return false; const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false; const cs = getComputedStyle(el); return cs.visibility !== 'hidden' && cs.display !== 'none'; };
  const nameOf = el => ((el.getAttribute('aria-label') || '') + ' ' + (el.getAttribute('title') || '') + ' ' + (el.innerText || '') + ' ' + (el.querySelector('img[alt]') ? el.querySelector('img[alt]').alt : '')).replace(/\s+/g, ' ').trim();
  vis.querySelectorAll('button, a[href], [role=button], summary').forEach(el => {
    if (!shown(el)) return;
    if (el.tagName === 'SUMMARY' && (el.innerText || '').trim()) return;
    if (!nameOf(el)) out.noname.push({tag: el.tagName, id: el.id, cls: (el.className || '').toString().slice(0, 40), html: el.outerHTML.slice(0, 110)});
  });
  document.querySelectorAll('img').forEach(im => {
    if (im.closest('[hidden]')) return;
    if (!im.hasAttribute('alt')) out.imgNoAlt.push({src: (im.getAttribute('src') || '').slice(-50), cls: (im.className || '').slice(0, 30)});
  });
  vis.querySelectorAll('input, select, textarea').forEach(el => {
    if (!shown(el)) return;
    if (el.type === 'hidden') return;
    const has = (el.labels && el.labels.length) || el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.getAttribute('title');
    if (!has) out.unlabeled.push({tag: el.tagName, type: el.type, id: el.id, cls: (el.className || '').toString().slice(0, 30), ph: el.getAttribute('placeholder') || ''});
  });
  vis.querySelectorAll('[role=tab]').forEach(el => {
    if (!shown(el)) return;
    const list = el.closest('[role=tablist]');
    const panel = el.getAttribute('aria-controls') ? document.getElementById(el.getAttribute('aria-controls')) : null;
    out.tabs.push({id: el.id || '', sel: el.getAttribute('aria-selected'), tabindex: el.getAttribute('tabindex'), tablist: !!list, controls: el.hasAttribute('aria-controls'), panelRole: panel ? (panel.getAttribute('role') || '(none)') : '(no-panel)', panelLabelled: panel ? (panel.getAttribute('aria-labelledby') || '') : ''});
  });
  vis.querySelectorAll('button, a[href], [role=button], summary, input, select, textarea, label.check-inline, label.check-item').forEach(el => {
    if (!shown(el)) return;
    const r = el.getBoundingClientRect();
    if (r.height >= 43.5) return;
    const cs = getComputedStyle(el);
    if (el.tagName === 'INPUT' && (el.type === 'checkbox' || el.type === 'radio')) { /* label handles */ }
    out.small.push({tag: el.tagName, type: el.type || '', id: el.id || '', cls: (el.className || '').toString().slice(0, 34), w: Math.round(r.width), h: Math.round(r.height), fs: Math.round(parseFloat(cs.fontSize) * 10) / 10, t: (el.innerText || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 22)});
  });
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let t;
  const seen = new Set();
  while ((t = w.nextNode())) {
    const txt = (t.nodeValue || '').trim(); if (!txt) continue;
    const el = t.parentElement; if (!el || seen.has(el) || el.closest('[hidden]') || el.closest('svg')) continue;
    if (el.getAttribute('aria-hidden') === 'true' || el.classList.contains('sr-only')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden') continue;
    const fs = parseFloat(cs.fontSize); if (fs < 11) { seen.add(el); out.tinyText.push({fs: Math.round(fs * 100) / 100, cls: (el.className || el.tagName).toString().slice(0, 30), t: txt.slice(0, 20)}); }
  }
  return JSON.stringify(out);
}"""

FOCUS = r"""() => {
  const a = document.activeElement; if (!a || a === document.body) return JSON.stringify(null);
  const cs = getComputedStyle(a); const r = a.getBoundingClientRect();
  return JSON.stringify({tag: a.tagName, id: a.id, cls: (a.className || '').toString().slice(0, 34), outline: cs.outlineStyle + ' ' + cs.outlineWidth + ' ' + cs.outlineColor, shadow: cs.boxShadow.slice(0, 50), oy: Math.round(r.top), t: (a.innerText || a.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 18)});
}"""

res = {'base': BASE, 'dev': {}}

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        agg = {'noname': {}, 'imgNoAlt': {}, 'unlabeled': {}, 'tabs': {}, 'small': {}, 'tinyText': {}}
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(700 if st not in ('live', 'sites', 'news', 'spacearchive') else 1200)
            if st == 'catalog':
                pg.evaluate("()=>{ const b=document.querySelector('#tabObjects'); if(b) b.click(); }"); pg.wait_for_timeout(500)
            d = json.loads(pg.evaluate(AUDIT))
            for k in ('noname', 'imgNoAlt', 'unlabeled', 'small', 'tinyText'):
                for x in d[k]:
                    key = (x.get('tag', ''), x.get('type', ''), x.get('id', ''), x.get('cls', ''), x.get('h', ''), x.get('t', '')[:12], x.get('fs', ''), x.get('ph', '')[:10])
                    if key not in agg[k]: agg[k][key] = {**x, 'st': [st]}
                    elif st not in agg[k][key]['st']: agg[k][key]['st'].append(st)
            for x in d['tabs']:
                key = (x['id'], x['sel'], x['tabindex'], x['tablist'], x['controls'], x['panelRole'], x['panelLabelled'])
                if key not in agg['tabs']: agg['tabs'][key] = {**x, 'st': [st]}
                elif st not in agg['tabs'][key]['st']: agg['tabs'][key]['st'].append(st)
        res['dev']['%dx%d' % (w, h)] = {k: list(v.values()) for k, v in agg.items()}
        ctx.close()
    br.close()

out = pathlib.Path('/workspace/tools-out/probe_v3216.json')
out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
for dev, d in res['dev'].items():
    print('=====', dev)
    for k in ('noname', 'imgNoAlt', 'unlabeled', 'tinyText', 'small', 'tabs'):
        v = d[k]
        print(' --', k, len(v))
        for x in v[:60]:
            print('   ', json.dumps(x, ensure_ascii=False)[:230])

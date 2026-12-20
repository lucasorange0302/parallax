#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.217 후보 탐색 2 — 떠 있는 요소(고정 버튼) 겹침 · 달력 카드 선택자 · 레이아웃 여백/타이포 토큰 · 카드 패딩 분포."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
out = {}

FIXED = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  const out = [];
  document.querySelectorAll('body *').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.position !== 'fixed' && cs.position !== 'sticky') return;
    const r = el.getBoundingClientRect(); if (r.width < 8 || r.height < 8) return;
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
    if (r.bottom < 0 || r.top > innerHeight) return;
    // 지금 보이는 글자와 겹치는가
    let hit = null;
    if (vis) {
      const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let t;
      while ((t = w.nextNode())) {
        const tx = (t.nodeValue || '').trim(); if (!tx) continue;
        const p = t.parentElement; if (!p || p.closest('[hidden]') || p.closest('svg')) continue;
        const pr = p.getBoundingClientRect(); if (pr.width < 2 || pr.height < 2) continue;
        if (pr.bottom < 0 || pr.top > innerHeight) continue;
        const ox = Math.min(r.right, pr.right) - Math.max(r.left, pr.left);
        const oy = Math.min(r.bottom, pr.bottom) - Math.max(r.top, pr.top);
        if (ox > 4 && oy > 4) {
          // p 자체가 떠 있는 요소 안이면 무시
          if (el.contains(p) || p.contains(el)) continue;
          const pcs = getComputedStyle(p); if (pcs.visibility === 'hidden' || pcs.display === 'none') continue;
          // 조상이 그 요소를 덮고 있으면(설명 등) 그래도 기록
          hit = {t: tx.slice(0, 26), cls: (p.className || p.tagName).toString().slice(0, 24), ox: Math.round(ox), oy: Math.round(oy)};
          break;
        }
      }
    }
    const id = el.id, cls = (el.className || '').toString().slice(0, 36), tag = el.tagName;
    out.push({tag, id, cls, x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: Math.round(r.height), hit});
  });
  // 중복 정리
  const seen = new Set(); const uniq = [];
  for (const x of out) { const k = x.tag + x.id + x.cls + x.x + x.y; if (!seen.has(k)) { seen.add(k); uniq.push(x); } }
  return JSON.stringify(uniq);
}"""

CARDS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '{}';
  const rows = [];
  vis.querySelectorAll('.panel, .card, .summary-card, .site-card, .obj-card, .news-card, .bd-post, .bd-card, .ev-card, .event-card, .dday-card, .learn-card, .qa-card, .glossary-item, .hub-panel > .wrap > .section-head, .section-head, .panel > .wrap').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 40 || r.height < 30) return;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    rows.push({cls: (el.className || '').toString().slice(0, 30), pad: cs.padding, rad: cs.borderRadius, bg: cs.backgroundColor, border: cs.borderColor, gap: cs.gap, w: Math.round(r.width)});
  });
  return JSON.stringify(rows.slice(0, 40));
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        fixed_by_state = {}
        cards_by_state = {}
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('live', 'sites', 'news', 'spacearchive') else 1100)
            f = json.loads(pg.evaluate(FIXED))
            f = [x for x in f if x['id'] not in ('siteHeader', 'tabBar') and 'header' not in x['cls'] and 'tabbar' not in x['cls'].lower()]
            if f: fixed_by_state[st] = f
            c = json.loads(pg.evaluate(CARDS))
            if c: cards_by_state[st] = c
        out['%dx%d' % (w, h)] = {'fixed': fixed_by_state, 'cards': cards_by_state}
        ctx.close()
    br.close()

pathlib.Path('/workspace/tools-out/probe2_v3217.json').write_text(json.dumps(out, ensure_ascii=True, indent=1), encoding='utf-8')
import sys as _s
def _p(x): _s.stdout.write(x.encode('utf-8', 'replace').decode('utf-8') + '\n')
for dev, d in out.items():
    _p('===== ' + dev + ' FIXED/overlap')
    for st, arr in d['fixed'].items():
        for x in arr:
            _p('  %-11s %-12s #%-14s .%-30s %dx%d @%d,%d HIT %s' % (st, x['tag'], x['id'], x['cls'], x['w'], x['h'], x['x'], x['y'], json.dumps(x['hit'], ensure_ascii=False)))
    _p('===== ' + dev + ' CARDS (unique)')
    seen = {}
    for st, arr in d['cards'].items():
        for x in arr:
            k = (x['cls'], x['pad'], x['rad'], x['bg'], x['border'])
            if k not in seen: seen[k] = {**x, 'st': [st]}
            elif st not in seen[k]['st']: seen[k]['st'].append(st)
    for k, x in seen.items():
        _p('  %-28s pad=%-22s rad=%-14s bg=%s border=%s [%s]' % (x['cls'], x['pad'], x['rad'], x['bg'][:22], x['border'][:24], ','.join(x['st'][:4])))

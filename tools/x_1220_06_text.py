#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.206 실서버 문구·라벨 실측 (390) — 긴 버튼, 중복 설명, 숫자–단위 띄어쓰기, 문장부호."""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
DUMP = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '{}';
  const seen = new Set(); const out = [];
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT);
  let t;
  while ((t = w.nextNode())) {
    const txt = (t.nodeValue || '').replace(/\s+/g, ' ').trim(); if (txt.length < 2) continue;
    const el = t.parentElement; if (!el || seen.has(el)) continue;
    if (el.closest('[hidden],svg,script,style')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    seen.add(el);
    const br = (el.tagName === 'BUTTON' || el.tagName === 'A' || !!el.closest('button,a'));
    const cls = (el.className || '').toString().slice(0, 40);
    out.push({tag: el.tagName, cls, br, fs: Math.round(parseFloat(cs.fontSize) * 10) / 10, t: txt.slice(0, 140)});
  }
  return JSON.stringify(out);
}"""
res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(700 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1200)
        res[st] = json.loads(pg.evaluate(DUMP))
    ctx.close(); br.close()

# analysis
pats = {
    'digit_space_unit': re.compile(r'\d\s+(년|개|곳|명|점|분|초|시간|일|월|등|배|킬로|km|px|°|%|AU|광년|시간)'),
    'double_space': re.compile(r'\S  +\S'),
    'ellipsis_dots': re.compile(r'\.\.\.|…'),
    'paren_repeat': re.compile(r'\([^)]*\)\s*\([^)]*\)'),
}
rep = {}
for st, rows in res.items():
    issues = []
    for r in rows:
        for k, pat in pats.items():
            m = pat.search(r['t'])
            if m and k != 'ellipsis_dots':
                issues.append({'k': k, 'm': m.group(0), 't': r['t'][:60], 'cls': r['cls']})
        if r['br'] and len(r['t']) >= 22:
            issues.append({'k': 'long_button', 'n': len(r['t']), 't': r['t'][:70], 'cls': r['cls']})
    rep[st] = issues
pathlib.Path('/workspace/tmp/v3207/text_dump_3206.json').write_text(json.dumps({'res': res, 'issues': rep}, ensure_ascii=False, indent=1), encoding='utf-8')
for st, iss in rep.items():
    if iss:
        print('==', st, len(iss))
        for x in iss[:12]: print('  ', json.dumps(x, ensure_ascii=False)[:200])

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 08시 — 전 화면 텍스트 수집·이상 패턴 탐지 (실서버/로컬)"""
import json
import pathlib
import re
import sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path(__file__).resolve().parent / 'out'
OUT.mkdir(exist_ok=True)

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

GET = r"""() => {
  const sec = document.querySelector('section[data-view]');
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  for (const s of vis) {
    const w = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = w.nextNode())) {
      const el = n.parentElement;
      if (!el) continue;
      const cs = getComputedStyle(el);
      if (cs.display === 'none' || cs.visibility === 'hidden') continue;
      const t = n.nodeValue.replace(/\s+/g, ' ').trim();
      if (!t) continue;
      const r = el.getBoundingClientRect();
      if (r.width < 1 || r.height < 1) continue;
      out.push([el.tagName.toLowerCase() + '.' + (el.className || '').toString().split(' ')[0], t]);
    }
  }
  return out;
}"""


def main():
    rows = {}
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        for w, h, mob in [(390, 844, True), (1280, 800, False)]:
            page_name = 'mobile.html' if mob else 'desktop.html'
            ctx, pg, errs = T.open_page(br, BASE, page_name, '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            for st in STATES:
                try:
                    pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                    pg.wait_for_timeout(700)
                    data = pg.evaluate(GET)
                except Exception as e:
                    data = [['ERR', str(e)]]
                rows['%s@%d' % (st, w)] = data
            ctx.close()
        br.close()

    (OUT / 'text_1218.json').write_text(json.dumps(rows, ensure_ascii=False), encoding='utf-8')

    pats = {
        'undefined': r'undefined', 'NaN': r'\bNaN\b', 'null': r'\bnull\b',
        'Infinity': r'Infinity', 'objectObj': r'\[object',
        'dashdash': r'(?<![\d-])--(?![\d-])', 'dblspace': r'\S  \S',
        'repeak': r'(\b[가-힣]{2,}\b)\s+\1', 'q': r'\?\?',
        'midEllipsis': r'…\.', 'dot2': r'\.\.(?!\.)',
    }
    print('== 이상 패턴 ==')
    for k, pat in pats.items():
        rx = re.compile(pat)
        hits = []
        for key, data in rows.items():
            for cls, t in data:
                if rx.search(t):
                    hits.append((key, t[:110]))
        if hits:
            print(k, len(hits))
            for h in hits[:6]:
                print('   ', h)

    # 날짜·시각·퍼센트 표기 모음
    print('\n== 표기 모음 ==')
    agg = Counter()
    ex = {}
    for key, data in rows.items():
        for cls, t in data:
            for m in re.findall(r'\d{4}[.\-/]\s?\d{1,2}[.\-/]\s?\d{1,2}', t):
                agg['date:' + re.sub(r'\d', '9', m)] += 1
                ex.setdefault('date:' + re.sub(r'\d', '9', m), (key, t[:80]))
            for m in re.findall(r'\d+\s?%', t):
                agg['pct:' + ('sp' if ' ' in m else 'nos')] += 1
            for m in re.findall(r'\d+\s?(?:분|초|시간|일|개|곳|명|회|km|m|°|등급|점)', t):
                agg['unit:' + ('sp' if ' ' in m else 'nos')] += 1
    for k, v in sorted(agg.items(), key=lambda x: -x[1]):
        print(' ', k, v, ex.get(k, ''))


main()

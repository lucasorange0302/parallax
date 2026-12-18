#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.155 탐침 — 한글 낱말 중간에서 줄이 바뀌는 곳 찾기

  블록 안 직접 텍스트를 글자 단위 Range 로 재어, 같은 줄에 있는 글자를 모읍니다.
  줄이 바뀌는 자리 앞뒤가 공백이 아니고 둘 다 한글이면 '낱말 중간 끊김'으로 셉니다.
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = (sys.argv[2].split(',') if len(sys.argv) > 2 else
          ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
           'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
           'lab', 'manual', 'mypage'])
W = int(sys.argv[3]) if len(sys.argv) > 3 else 390

PROBE = r"""() => {
  const HANGUL = /[가-힣]/;
  const out = [];
  const skip = el => {
    const cs = getComputedStyle(el);
    if (cs.whiteSpace === 'pre' || cs.whiteSpace === 'nowrap') return true;
    if (cs.writingMode !== 'horizontal-tb') return true;
    return false;
  };
  const host = document.querySelectorAll('section[data-view]:not([hidden])');
  host.forEach(sec => {
    sec.querySelectorAll('p, li, h1, h2, h3, h4, span, div, blockquote, td, dt, dd, summary, label, figcaption, a, button').forEach(el => {
      if (skip(el)) return;
      const direct = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim().length > 3);
      if (!direct.length) return;
      const r = el.getBoundingClientRect();
      if (r.width < 40 || r.height < 8) return;
      // 글자별 줄 번호
      const chars = [];
      direct.forEach(tn => {
        const txt = tn.textContent;
        for (let i = 0; i < txt.length; i++) {
          const rg = document.createRange();
          rg.setStart(tn, i); rg.setEnd(tn, i + 1);
          const rc = rg.getBoundingClientRect();
          if (rc.width === 0 && rc.height === 0) continue;
          chars.push({ ch: txt[i], line: Math.round(rc.top / 4) + ':' + Math.round(rc.height) });
        }
      });
      if (chars.length < 6) return;
      let breaks = [];
      for (let i = 1; i < chars.length; i++) {
        if (chars[i].line !== chars[i - 1].line) {
          const a = chars[i - 1].ch, b = chars[i].ch;
          if (HANGUL.test(a) && HANGUL.test(b)) breaks.push(a + '|' + b);
        }
      }
      if (breaks.length) out.push({ cls: (el.className.toString() || el.tagName).slice(0, 40),
                                    t: (el.textContent || '').trim().slice(0, 46), b: breaks.slice(0, 4) });
    });
  });
  return JSON.stringify(out);
}"""

srv, base = (None, BASE) if BASE else T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        mob = W < 700
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(W, 844 if mob else 800), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        total = 0
        for v in STATES:
            pg.evaluate("location.hash = '#%s'" % v)
            pg.wait_for_timeout(1400 if v in ('live', 'skymap', 'sites', 'spacearchive') else 800)
            rows = json.loads(pg.evaluate(PROBE))
            total += len(rows)
            if rows:
                print('[%s] %d곳' % (v, len(rows)))
                for r in rows[:8]:
                    print('   ', r['cls'], '|', r['t'], '|', r['b'])
        print('합계 %d곳' % total)
        br.close()
finally:
    if srv:
        srv.shutdown()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🍪 v3.156 눈으로 고르기 — 쿠키가 기록관 카드 본문/체크리스트 행/학습관 카드 글자 위에
   있을 때 불투명도 1 · .40 · .15 를 각각 찍어 비교합니다."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3156/preview')
OUT.mkdir(parents=True, exist_ok=True)

PLACE = r"""(sel) => {
  const els = [...document.querySelectorAll(sel)];
  const H = innerHeight, W = innerWidth;
  const el = els.find(e => {
    const r = e.getBoundingClientRect();
    return r.top > 120 && r.bottom < H - 140 && r.width > 120 && (e.textContent || '').trim().length > 8;
  }) || els[0];
  if (!el) return null;
  el.scrollIntoView({ block: 'center' });
  return true;
}"""

PLACE2 = r"""(sel) => {
  const els = [...document.querySelectorAll(sel)];
  const H = innerHeight, W = innerWidth;
  const el = els.find(e => {
    const r = e.getBoundingClientRect();
    return r.top > 100 && r.bottom < H - 130 && r.width > 120 && (e.textContent || '').trim().length > 8;
  }) || els[0];
  if (!el) return null;
  const r = el.getBoundingClientRect();
  const x = Math.min(Math.max(0, r.left + 10), W - 44);
  const y = Math.min(Math.max(0, r.top + Math.min(14, r.height / 2 - 20)), H - 44);
  const cf = document.getElementById('cookieFloat');
  cf.hidden = false;
  cf.style.setProperty('transform', 'translate3d(' + x + 'px,' + y + 'px,0)', 'important');
  cf.style.setProperty('display', 'block', 'important');
  return {x: Math.round(x), y: Math.round(y), w: Math.round(r.width), h: Math.round(r.height),
          text: (el.textContent || '').trim().slice(0, 40)};
}"""


def main():
    srv, base = T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for state, sel, tag in [('records', '.rec-facts li', 'records_facts'),
                                ('records', '.rec-doubt', 'records_doubt'),
                                ('plan', '#checklistList label', 'plan_check'),
                                ('learn', '.learn-tile small, .lt-sub, .learn-tile', 'learn_card')]:
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.evaluate("location.hash = '#%s'" % state)
            pg.wait_for_timeout(1400)
            pg.evaluate(PLACE, sel)
            pg.wait_for_timeout(400)
            info = pg.evaluate(PLACE2, sel)
            print(state, sel, info, 'errs', len(errs))
            if not info:
                ctx.close()
                continue
            box = {'x': max(0, info['x'] - 60), 'y': max(0, info['y'] - 30), 'width': 240, 'height': 100}
            for op in ['1', '0.4', '0.15']:
                pg.evaluate("(o) => document.getElementById('cookieFloat').style.setProperty('opacity', o, 'important')", op)
                pg.wait_for_timeout(150)
                pg.screenshot(path=str(OUT / ('%s_op%s.png' % (tag, op.replace('.', '')))), clip=box)
            ctx.close()
        br.close()
    print('saved', OUT)


if __name__ == '__main__':
    main()

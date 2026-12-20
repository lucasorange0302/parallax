#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.183 탐색용 — 20화면에서 여백·모서리·글자 위계의 불균일을 실측(보이는 화면만)."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

PROBE = r"""() => {
  const vis = el => {
    if (!el) return false;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) return false;
    const cs = getComputedStyle(el);
    return cs.display !== 'none' && cs.visibility !== 'hidden' && el.offsetParent !== null;
  };
  const secs = [...document.querySelectorAll('.section')].filter(vis);
  const out = [];
  secs.forEach(s => {
    const scs = getComputedStyle(s);
    const head = s.querySelector('.section-head');
    const sub = s.querySelector('.section-sub');
    const h2 = s.querySelector('.section-head h2');
    const kids = [...s.children].filter(vis);
    const boxes = kids.map(k => {
      const r = k.getBoundingClientRect();
      const cs = getComputedStyle(k);
      return {cls: (k.className || '').toString().slice(0, 34), t: Math.round(r.top), b: Math.round(r.bottom),
              mt: cs.marginTop, mb: cs.marginBottom, pt: cs.paddingTop, pb: cs.paddingBottom,
              rad: cs.borderRadius, sh: (cs.boxShadow || '').slice(0, 80)};
    });
    const gaps = [];
    for (let i = 1; i < boxes.length; i++) gaps.push(boxes[i].t - boxes[i - 1].b);
    const sb = Math.round(s.getBoundingClientRect().bottom);
    const lastB = boxes.length ? boxes[boxes.length - 1].b : null;
    out.push({
      id: s.id, pt: scs.paddingTop, pb: scs.paddingBottom,
      headGap: (head && h2) ? Math.round(h2.getBoundingClientRect().top - head.getBoundingClientRect().top) : null,
      h2ToSub: (h2 && sub) ? Math.round(sub.getBoundingClientRect().top - h2.getBoundingClientRect().bottom) : null,
      subToFirst: (sub && kids.length) ? Math.round(boxes[0].t - sub.getBoundingClientRect().bottom) : null,
      gaps: gaps, boxes: boxes.length, tail: lastB === null ? null : sb - lastB,
      kids: boxes.slice(0, 6)
    });
  });
  return JSON.stringify(out);
}"""


def main():
    base = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
    srv = None
    if not base:
        srv, base = T.local_server()
    res = {}
    with sync_playwright() as p:
        br = p.chromium.launch()
        for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
            page = 'mobile.html' if mob else 'desktop.html'
            ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
            for st in STATES:
                pg.evaluate("location.hash = '#%s'" % st)
                pg.wait_for_timeout(800)
                res['%s@%d' % (st, w)] = json.loads(pg.evaluate(PROBE))
            ctx.close()
        br.close()
    if srv:
        srv.shutdown()
    json.dump(res, open('/tmp/probe_v3183.json', 'w'), ensure_ascii=False)
    for k, v in res.items():
        for s in v:
            print(k, '|', s['id'], 'pt', s['pt'], 'pb', s['pb'], 'headGap', s['headGap'], 'h2-sub', s['h2ToSub'],
                  'sub-first', s['subToFirst'], 'gaps', s['gaps'][:8], 'tail', s['tail'], 'kids', s['boxes'])


if __name__ == '__main__':
    main()

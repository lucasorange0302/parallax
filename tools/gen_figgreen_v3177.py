#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.177 — 학습관 그림에 박힌 초록(민트 rgba(126,224,192,α)) fill/stroke → 레드라이트 CSS 규칙 생성

  · 민트 #7ee0c0 은 정상 모드의 --accent-2(보조 강조색)입니다. 레드라이트에서 --accent-2 는
    #ff8a5c 로 바뀌는데, 값을 직접 박아 그린 그림들만 민트로 남아 초록 점·선·바탕이 보였습니다.
  · 파랑(v3.176)은 붉은 주황(#e28766 계열)으로, 민트는 **금빛(#dbab63 계열)** 으로 옮깁니다 —
    한 그림에 파랑 계열과 민트 계열이 함께 나오므로 색 계열을 나눠야 위계가 남습니다.
  · 밝기(휘도) 비율은 파랑과 같은 0.74 를 써서 그림 안의 밝기 순서를 지킵니다(민트 > 파랑).
  · 알파는 그대로 둡니다.
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

JS = r"""() => {
  let host = document.getElementById('probeFigs');
  if (!host) { host = document.createElement('div'); host.id = 'probeFigs'; document.body.appendChild(host); }
  const vals = [];
  window.LearnFigs.keys.forEach(k => {
    host.innerHTML = window.LearnFigs.html(k);
    host.querySelectorAll('svg *').forEach(el => {
      ['fill', 'stroke'].forEach(attr => {
        const v = el.getAttribute(attr); if (!v || v === 'none') return;
        vals.push(k + '|' + attr + '=' + v);
      });
    });
  });
  host.innerHTML = '';
  return JSON.stringify(vals);
}
"""


def parse(v):
    v = v.strip()
    if v.startswith('#'):
        h = v[1:]
        if len(h) == 3:
            h = ''.join(c * 2 for c in h)
        if len(h) != 6:
            return None, None, None
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)), 1.0, True
    m = v.replace('rgba(', '').replace('rgb(', '').replace(')', '').split(',')
    if len(m) < 3:
        return None, None, None
    rgb = tuple(int(float(x)) for x in m[:3])
    a = float(m[3]) if len(m) > 3 else 1.0
    return rgb, a, False


def lum(rgb):
    def f(c):
        c /= 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def is_greenish(rgb):
    r, g, b = rgb
    return g > r + 25 and g > b + 10


def gold(rgb):
    """휘도 비율 0.74 를 지키며 금빛 (k, 0.78k, 0.45k) 로."""
    target = min(0.60, lum(rgb) * 0.74)

    def col(k):
        return (min(255.0, k * 255.0), min(255.0, k * 0.78 * 255.0), min(255.0, k * 0.45 * 255.0))

    lo, hi = 0.0, 1.0
    for _ in range(48):
        mid = (lo + hi) / 2
        if lum(col(mid)) < target:
            lo = mid
        else:
            hi = mid
    c = col((lo + hi) / 2)
    return (int(round(c[0])), int(round(c[1])), int(round(c[2])))


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.wait_for_timeout(1500)
            raw = json.loads(pg.evaluate(JS))
            ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()

    per = {}
    for row in raw:
        fig, kv = row.split('|', 1)
        per.setdefault(kv, set()).add(fig)

    lines = []
    info = []
    for kv in sorted(per):
        attr, val = kv.split('=', 1)
        rgb, a, is_hex = parse(val)
        if rgb is None or not is_greenish(rgb):
            continue
        w = gold(rgb)
        new = ('#%02x%02x%02x' % w) if is_hex else 'rgba(%d,%d,%d,%s)' % (w[0], w[1], w[2], ('%g' % a))
        lines.append('body.red svg [%s="%s"] { %s: %s; }' % (attr, val, attr, new))
        info.append((kv, '#%02x%02x%02x' % w, round(lum(w), 3), len(per[kv])))
    print('\n'.join(lines))
    print('/* 규칙 %d개 — 값 %d종 */' % (len(lines), len(info)))
    print('/*', json.dumps(info, ensure_ascii=False)[:1200], '*/')


if __name__ == '__main__':
    main()

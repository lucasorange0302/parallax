#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""학습관 그림에 박힌 파란 fill/stroke → 레드라이트 CSS 규칙 생성(v3)

  · 작성값(hex · rgb · rgba)을 그대로 받아, **상대 휘도는 지키고 색만** 붉은 기운으로 옮깁니다.
    (레드라이트는 색 정보를 포기하고 어둠 적응을 얻는 화면이라, 밝기 순서만 남깁니다.)
  · 알파는 그대로 둡니다(옅은 바탕은 옅게, 진한 선은 진하게).
  · 결과는 stdout 으로 — styles.css 의 v3.176 블록에 붙여 넣습니다.
"""
import json
import pathlib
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
        vals.push(attr + '=' + v);
      });
    });
  });
  host.innerHTML = '';
  return JSON.stringify(vals);
}"""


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


def is_bluish(rgb):
    r, g, b = rgb
    return b > r + 25 and b > g + 10


def warm(rgb):
    """상대 휘도의 **순서**를 지키고 색만 붉은 기운으로 — (k, 0.60k, 0.45k) 의 k 를 이진탐색
       (붉은 계열만으로는 밝은 파랑의 휘도를 그대로 낼 수 없어 — 최대 0.42 — 비율을 곱해 옮깁니다."""
    target = min(0.42, lum(rgb) * 0.75)

    def col(k):
        return (min(255.0, k * 255.0), min(255.0, k * 0.60 * 255.0), min(255.0, k * 0.45 * 255.0))

    lo, hi = 0.0, 1.0
    for _ in range(48):
        mid = (lo + hi) / 2
        if lum(col(mid)) < target:
            lo = mid
        else:
            hi = mid
    c = col((lo + hi) / 2)
    r, g, b = int(round(c[0])), int(round(c[1])), int(round(c[2]))
    if r < 40:           # 아주 어두운 값도 붉은 기운은 남깁니다
        r, g = min(255, r + 24), max(0, g - 6)
    return (r, g, b)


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

    seen = {}
    for key in raw:
        seen[key] = seen.get(key, 0) + 1

    lines = []
    for key in sorted(seen):
        attr, val = key.split('=', 1)
        rgb, a, is_hex = parse(val)
        if rgb is None or not is_bluish(rgb):
            continue
        w = warm(rgb)
        new = ('#%02x%02x%02x' % w) if is_hex else 'rgba(%d,%d,%d,%s)' % (w[0], w[1], w[2], ('%g' % a))
        lines.append('body.red svg [%s="%s"] { %s: %s; }' % (attr, val, attr, new))
    print('\n'.join(lines))
    print('/* 규칙 %d개 */' % len(lines))


if __name__ == '__main__':
    main()

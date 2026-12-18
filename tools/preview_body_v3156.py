#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🍪 v3.156 눈으로 고르기 — 본문 위 쿠키의 배율·불투명도 세 안을 나란히 찍어 비교합니다."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3156/preview')
OUT.mkdir(parents=True, exist_ok=True)


def main():
    srv, base = T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390, 844), mobile=True)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.wait_for_timeout(1600)
        pg.evaluate("""() => {
          const real = document.getElementById('cookieFloat');
          real.style.setProperty('display', 'none', 'important');
          const mk = (id, x, y, op, sc) => {
            const d = document.createElement('div');
            d.className = 'cookie-float';
            d.style.cssText = 'position:fixed;left:0;top:0;z-index:99999;transition:none;opacity:' + op +
              ';transform:translate3d(' + x + 'px,' + y + 'px,0)';
            d.innerHTML = '<button class="cookie-float-btn" style="transition:none"><span aria-hidden="true">🍪</span></button>';
            const b = d.querySelector('.cookie-float-btn');
            b.style.transform = 'rotate(12deg) scale(' + sc + ')';
            document.body.appendChild(d);
          };
          const p = document.querySelector('.rec-lead');
          const r = p.getBoundingClientRect();
          mk('g1', 26, r.top + 6, 0.55, 0.45);
          mk('g2', 26, r.top + 46, 0.70, 0.50);
          mk('g3', 300, r.top + 6, 1.00, 0.50);
        }""")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT / 'body_variants.png'))
        br.close()
    from PIL import Image
    im = Image.open(OUT / 'body_variants.png')
    print('saved', im.size)


if __name__ == '__main__':
    main()

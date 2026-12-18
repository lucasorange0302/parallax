#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""레드라이트에서 .tw-bar(밤의 띠)가 실제 화면에서 붉게 그려지는지 픽셀로 확인"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
from PIL import Image

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
OUT = pathlib.Path('screenshots/v3176probe')
OUT.mkdir(parents=True, exist_ok=True)


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.wait_for_timeout(1000)
            pg.keyboard.press('r')
            pg.wait_for_timeout(500)
            pg.evaluate("location.hash = '#guide'")
            pg.wait_for_timeout(1500)
            boxes = pg.evaluate("""() => Array.from(document.querySelectorAll('#twilightList .tw-bar')).map(e => {
                const r = e.getBoundingClientRect();
                return { x: Math.round(r.x + r.width * 0.8), y: Math.round(r.y + r.height / 2), w: Math.round(r.width), h: Math.round(r.height),
                         f: getComputedStyle(e).filter }; })""")
            print('bars', boxes)
            for i, b in enumerate(boxes):
                el = pg.query_selector_all('#twilightList .tw-bar')
                el[i].scroll_into_view_if_needed()
                pg.wait_for_timeout(300)
                shot = OUT / ('twbar_%d.png' % i)
                pg.screenshot(path=str(shot))
                img = Image.open(shot).convert('RGB')
                # 스크롤 뒤 좌표를 다시 읽습니다
                bb = el[i].bounding_box()
                px = img.getpixel((int(bb['x'] + bb['width'] * 0.8), int(bb['y'] + bb['height'] / 2)))
                print(' bar%d px %s filter %s' % (i, px, pg.evaluate("(i) => getComputedStyle(document.querySelectorAll('#twilightList .tw-bar')[i]).filter", i)))
            ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""레드라이트 화면 픽셀 분석 — 남은 푸른 빛을 화면별로 세기(캔버스 포함)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
from PIL import Image

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'red'
RED = (sys.argv[3] if len(sys.argv) > 3 else '1') == '1'
OUT = pathlib.Path('/workspace/screenshots/v3189')
OUT.mkdir(parents=True, exist_ok=True)

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']


def analyze(path):
    im = Image.open(path).convert('RGB')
    px = im.load()
    w, h = im.size
    blue = green = tot = 0
    spots = {}
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            r, g, b = px[x, y]
            tot += 1
            if max(r, g, b) < 60:
                continue
            if b > r + 18 and b >= g:
                blue += 1
                spots[(x // 40, y // 40)] = spots.get((x // 40, y // 40), 0) + 1
            elif g > r + 18 and g > b + 6:
                green += 1
    return {'blue': blue, 'green': green, 'tot': tot,
            'spots': sorted(spots.items(), key=lambda kv: -kv[1])[:4]}


with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','%s');}catch(e){}" % ('1' if RED else '0'))
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1000)
    print('red?', pg.evaluate("document.body.classList.contains('red')"))
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(1400)
        path = OUT / ('%s_%s.png' % (TAG, st))
        pg.screenshot(path=str(path))
        d = analyze(path)
        if d['blue'] or d['green']:
            print('%-13s blue=%-5d green=%-5d %s' % (st, d['blue'], d['green'], d['spots']), flush=True)
        else:
            print('%-13s 0' % st, flush=True)
    ctx.close()
    br.close()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.185 탐색 — 20화면 표시 글 전문을 떠서 표기(단위·용어) 변형을 셉니다."""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
OUT = pathlib.Path('/workspace/tmp/x185_text')
OUT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 900), mobile=False)
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    for st in STATES:
        pg.evaluate("s => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(900)
        txt = pg.evaluate("() => (document.querySelector('section[data-view]:not([hidden])') || document.body).innerText")
        (OUT / (st + '.txt')).write_text(txt, encoding='utf-8', errors='replace')
    ctx.close()
    br.close()

all_txt = {}
for st in STATES:
    all_txt[st] = (OUT / (st + '.txt')).read_text(encoding='utf-8', errors='replace')

# 후보 용어 변형
TERMS = {
    '라이브': [r'라이브 ?뷰', r'라이브 ?하늘', r'라이브'],
    '관측지수': [r'천체 관측 지수', r'관측 ?지수', r'관측지수'],
    '명소': [r'관측 명소', r'천체관측 명소', r'명소'],
    '도감': [r'통합 도감', r'별자리 도감', r'도감'],
    '달력': [r'밤하늘 달력', r'천문 달력', r'달력'],
    '고도': [r'고도'],
    '시지름': [r'시지름', r'겉보기 크기'],
    '등급': [r'겉보기 등급', r'등급'],
}
print('== 용어 변형 (화면 수 / 총 개수)')
for k, pats in TERMS.items():
    for p in pats:
        n = sum(len(re.findall(p, t)) for t in all_txt.values())
        if n:
            print('  %-8s %-18s %d' % (k, p, n))

print('\n== 단위 표기 (숫자+단위 문자열 상위)')
cnt = {}
for t in all_txt.values():
    for m in re.findall(r'\d[\d,\.]* ?(?:km/s|km|m/s|°|″|′|%|도|분|초|년|월|일|시|AU|ly|K|배|개|곳|명|회|등급)', t):
        cnt[m] = cnt.get(m, 0) + 1
for m, c in sorted(cnt.items(), key=lambda x: -x[1])[:70]:
    print('  %-12s %d' % (m, c))

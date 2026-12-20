#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.210 명소 URL 브라우저 확인 — 강화 마니산 · 제주별빛누리공원 + 대안 후보."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright

URLS = [
    ('강화 마니산(현행)', 'https://www.ganghwa.go.kr/manisan/'),
    ('강화 마니산 alt 관광', 'https://www.ganghwa.go.kr/open_content/tour/'),
    ('강화군 문화관광', 'https://www.ganghwa.go.kr/open_content/culture/'),
    ('제주별빛누리공원(현행)', 'https://www.jejusi.go.kr/star/main.do'),
    ('제주별빛누리 visitjeju', 'https://www.visitjeju.net/kr/detail/view?contentsid=CONT_000000000500370'),
    ('별빛누리공원 alt', 'https://www.jejusi.go.kr/'),
]
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for name, u in URLS:
        pg = br.new_page()
        try:
            r = pg.goto(u, wait_until='domcontentloaded', timeout=25000)
            pg.wait_for_timeout(1800)
            info = {'name': name, 'url': u, 'status': r.status if r else None, 'final': pg.url, 'title': pg.title()[:60]}
        except Exception as e:
            info = {'name': name, 'url': u, 'err': str(e)[:80]}
        print(json.dumps(info, ensure_ascii=False), flush=True)
        pg.close()
    br.close()

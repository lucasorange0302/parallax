#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""개발자 창 일별 차트의 날짜 축·막대가 RPC의 KST 날짜와 맞는지 본다."""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from test_v3115 import open_page, open_dev, ADMIN
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx, pg, errs, _ = open_page(br, BASE, 390, 844, True, 'mobile', '#today', session=ADMIN)
    open_dev(pg)
    pg.click('[data-dev-tab="stats"]')
    pg.wait_for_timeout(900)
    out = pg.evaluate("""() => {
      const cards=[...document.querySelectorAll('.dev-card2')];
      const daily=cards.find(c=>c.textContent.includes('일별 접속'));
      const svg=daily.querySelector('svg');
      const labels=[...svg.querySelectorAll('text')].map(t=>t.textContent);
      const bars=[...svg.querySelectorAll('rect')].map(r=>r.querySelector('title')?r.querySelector('title').textContent:null).filter(Boolean);
      const pts=[...svg.querySelectorAll('circle')].map(c=>c.querySelector('title')?c.querySelector('title').textContent:null).filter(Boolean).slice(-3);
      const cap=daily.querySelector('.dev-cap')?daily.querySelector('.dev-cap').textContent:'';
      const kpis=[...document.querySelectorAll('.dev-mini-kpis .dev-kpi, .dev-mini-kpis > div')].map(e=>e.textContent.replace(/\\s+/g,' ').trim());
      return {labels, bars, pts, cap, kpis, today: new Date(Date.now()+9*3600000).toISOString().slice(0,10)};
    }""")
    print(json.dumps(out, ensure_ascii=False, indent=1)[:3000])
    print('errors', errs[:3])
    br.close()

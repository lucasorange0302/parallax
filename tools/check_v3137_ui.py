#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.137 — D-Day 카드·명소 카드 관측 지수 화면 확인 (로컬 서버)"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3137-survey')
OUT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844))
    pg.evaluate("()=>{const f=document.getElementById('firstVisit'); if(f) f.hidden=true;"
                "const c=document.getElementById('cookieFloat'); if(c) c.hidden=true;}")
    pg.wait_for_timeout(3000)
    print('errors', errs[:5])
    info = pg.evaluate("""() => {
      const cards = [...document.querySelectorAll('#ddayRail .dd-card')];
      return cards.map(c => ({
        title: c.querySelector('.dd-title').textContent,
        meta: c.querySelector('.dd-meta').textContent,
        rating: c.querySelector('.dd-rating') ? c.querySelector('.dd-rating').textContent : null,
        tip: c.querySelector('.dd-rating') ? c.querySelector('.dd-rating').title : null,
        aria: c.getAttribute('aria-label'),
        h: Math.round(c.getBoundingClientRect().height)
      }));
    }""")
    print(json.dumps(info, ensure_ascii=False, indent=1))
    pg.evaluate("()=>{const r=document.getElementById('ddayRail'); r.scrollIntoView({block:'center'});}")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT / 'new-dday.png'))
    # 명소
    pg.evaluate("()=>{ if (window.__views) __views.go('sites'); else location.hash='#sites'; }")
    pg.wait_for_timeout(6000)
    print('errors2', errs[:5])
    s = pg.evaluate("""() => {
      const cards = [...document.querySelectorAll('#siteGrid .site-card')];
      return {n: cards.length,
        first: cards.slice(0,4).map(c=>({name:c.querySelector('h3').textContent,
          stats: c.querySelector('.site-stats').textContent,
          score: c.querySelector('.site-score') ? c.querySelector('.site-score').textContent : null,
          tip: c.querySelector('.site-score') ? c.querySelector('.site-score').title : null})),
        note: document.getElementById('siteWxNote').textContent};
    }""")
    print(json.dumps(s, ensure_ascii=False, indent=1)[:2500])
    pg.evaluate("()=>{const g=document.getElementById('siteGrid'); g.scrollIntoView({block:'start'});}")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / 'new-sites.png'))
    # 성능: 34곳 지수 계산 시간
    perf = pg.evaluate("""() => {
      const t0 = performance.now();
      const out = [];
      const S = window.SKY_DATA.sites;
      S.forEach(s => { out.push(OneulBam.nightScoreAt(s.lat, s.lon, Number(s.bortle)||6, OneulBam.state.dateStr)); });
      return {ms: Math.round(performance.now() - t0), n: out.length,
              scores: out.map(o=>o.score).slice(0,10)};
    }""")
    print('perf(캐시된 달 정보)', perf)
    ctx.close(); br.close(); srv.shutdown()

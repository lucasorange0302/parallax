#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.137 — 오늘 밤 화면 세 곳(지수 근거·구름 칸·차트 발치) 수치 일치 확인"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

READ = """() => {
  const c = OneulBam.computeNight();
  const t = id => (document.getElementById(id) || {}).textContent || '';
  const nums = s => (s.match(/\\d+(?:\\.\\d+)?/g) || []);
  return {
    basisHour: c.basisHour == null ? null : c.basisHour,
    cloud: c.cloud == null ? null : Math.round(c.cloud),
    rain: c.rain ? {mm: c.rain.mm, prob: c.rain.prob, mmMax: c.rain.mmMax} : null,
    score: t('heroScoreNum'),
    basis: t('heroScoreBasis'),
    sideLbl: t('heroCloudLbl'),
    cloudSide: t('heroCloud'),
    pill: t('cloudPill'),
    foot: t('cloudFoot').slice(0, 220),
    note: t('cloudNote'),
    nightAvg: (function(){ const w = SkyWeather.cached(OneulBam.state.site.lat, OneulBam.state.site.lon, OneulBam.state.dateStr);
      if (!w || w.status !== 'ok') return null; return SkyWeather.cloudFor(w, {startH: 17, endH: 30}); })()
  };
}"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844))
    pg.wait_for_timeout(5000)
    pg.evaluate("()=>{const f=document.getElementById('firstVisit'); if(f) f.hidden=true;const c=document.getElementById('cookieFloat'); if(c) c.hidden=true;}")
    a = pg.evaluate(READ)
    print('— 기본(밤 평균)'); print(json.dumps(a, ensure_ascii=False, indent=1))
    pg.evaluate("() => OneulBam.setViewDate(OneulBam.state.dateStr, '22:00')")
    pg.wait_for_timeout(900)
    b = pg.evaluate(READ)
    print('— 시각 22:00'); print(json.dumps(b, ensure_ascii=False, indent=1))
    pg.evaluate("() => { const t = document.getElementById('timeInput'); t.value=''; t.dispatchEvent(new Event('change',{bubbles:true})); }")
    pg.wait_for_timeout(900)
    c2 = pg.evaluate(READ)
    print('— 시각 비움'); print(json.dumps(c2, ensure_ascii=False, indent=1))
    # 공유 텍스트
    txt = pg.evaluate("() => { OneulBam.setViewDate(OneulBam.state.dateStr, '22:00'); return ''; }")
    pg.wait_for_timeout(700)
    print('errors', errs[:4])
    ctx.close(); br.close(); srv.shutdown()

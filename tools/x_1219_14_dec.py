#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.201 남현님 결정 반영 before/after — before=v3.200 실서버 · after=로컬 v3.201."""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
SHOT = pathlib.Path('/workspace/screenshots/v3201'); SHOT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    if MODE == 'before':
        base = 'https://parallax-kr.vercel.app'; pre = 'before'; w0 = 2500
    else:
        srv, base = T.local_server(); pre = 'after'; w0 = 1700
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.add_style_tag(content='html{scroll-behavior:auto!important}')
    pg.wait_for_timeout(w0)
    try:
        pg.locator('#heroSummary').screenshot(path=str(SHOT / ('%s_hero_summary_390.png' % pre)), timeout=8000)
    except Exception as e: print('err hero', str(e)[:100])
    d = json.loads(pg.evaluate("""() => { const m=document.getElementById('heroMoonPct'), b=document.getElementById('heroScoreBasis'), s=document.getElementById('heroScoreNum');
      const n=OneulBam.nightScore(OneulBam.state.dateStr); const c=OneulBam.computeNight();
      return JSON.stringify({moon: m?m.textContent:'', basis: b?b.textContent:'', hero: s?s.textContent:'', night: n.score, illum: +(c.phase.illum*100).toFixed(1)}); }"""))
    print(pre, 'hero:', d)
    # 달력 — 오늘 칸·다음 이벤트
    pg.evaluate("location.hash = '#calendar'"); pg.wait_for_timeout(1400)
    try:
        pg.locator('.fresh-note').screenshot(path=str(SHOT / ('%s_calendar_freshnote_390.png' % pre)), timeout=6000)
    except Exception as e: print('err note', str(e)[:100])
    try:
        cell = pg.locator('.skc-day.is-today').first
        if cell.count() == 0: cell = pg.locator('.skc-day.is-pick, .skc-day.today').first
        if cell.count(): cell.scroll_into_view_if_needed(); pg.wait_for_timeout(250); cell.screenshot(path=str(SHOT / ('%s_calendar_todaycell_390.png' % pre)), timeout=6000)
    except Exception as e: print('err cell', str(e)[:100])
    try:
        el = pg.locator('#eventList .event-item.is-next').first
        if el.count():
            el.scroll_into_view_if_needed(); pg.wait_for_timeout(250)
            el.screenshot(path=str(SHOT / ('%s_calendar_nextevent_390.png' % pre)), timeout=6000)
    except Exception as e: print('err ev', str(e)[:100])
    # 명소 4곳 카드
    pg.evaluate("location.hash = '#sites'"); pg.wait_for_timeout(1500)
    for name, tag in [('영양 반딧불이천문대', 'sites_yy'), ('영천 보현산천문과학관', 'sites_yc'), ('김해천문대', 'sites_gh'), ('부산시민천문대', 'sites_bs')]:
        try:
            card = pg.locator('.site-card', has_text=name).first
            card.scroll_into_view_if_needed(); pg.wait_for_timeout(250)
            card.screenshot(path=str(SHOT / ('%s_%s_390.png' % (pre, tag))), timeout=7000)
        except Exception as e: print('err site', name, str(e)[:100])
    ctx.close()
    if MODE != 'before': srv.shutdown()
    br.close()
print('done', MODE)

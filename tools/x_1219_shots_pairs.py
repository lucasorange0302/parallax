#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.196 before/after 스크린샷 — before=v3.195 실서버(Vercel) · after=v3.196 로컬."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'after'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
SHOT = pathlib.Path('/workspace/screenshots/v3196'); SHOT.mkdir(parents=True, exist_ok=True)

WX_FIX = """try {
  const d = new Date(Date.now() + 9 * 3600000);
  const today = d.toISOString().slice(0, 10);
  const p = today.split('-').map(Number);
  const next = new Date(Date.UTC(p[0], p[1] - 1, p[2] + 1)).toISOString().slice(0, 10);
  const clouds = [39, 39, 17, 23, 37, 26, 37, 38, 66, 65, 59, 45, 47];
  const series = [];
  for (let a = 18; a <= 23; a++) series.push({ abs: a, hour: a, day: today, clock: a, cloud: clouds[a - 18], prob: 0, mm: 0 });
  for (let b = 0; b <= 6; b++) series.push({ abs: 24 + b, hour: b, day: next, clock: b, cloud: clouds[6 + b], prob: 0, mm: 0 });
  const snap = { status: 'ok', date: today, lat: 37.5665, lon: 126.978, series: series,
                 fetchedAt: Date.now() - 60000, tz: 'Asia/Seoul' };
  localStorage.setItem('skywx.37.57|126.98|' + today, JSON.stringify({ ts: Date.now(), snap: snap }));
} catch (e) {}"""


def run():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv = None
        if MODE == 'before':
            base = 'https://parallax-kr.vercel.app'; prefix = 'before'
        else:
            srv, base = T.local_server(); prefix = 'after'
        wait0 = 2600 if MODE == 'before' else 1600
        waitS = 900 if MODE == 'before' else 650

        def open_at(hash_, w=390, h=844, mob=True):
            ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', hash_,
                                        viewport=(w, h), mobile=mob, init_extra=WX_FIX)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(wait0)
            return ctx, pg, errs

        def shot_handle(el, name):
            try:
                el.scroll_into_view_if_needed(); pg.wait_for_timeout(260)
                el.screenshot(path=str(SHOT / name)); return True
            except Exception as e:
                print('shot_err', name, str(e)[:90]); return False

        def by_text(pg, sel, text):
            h = pg.evaluate_handle("""([sel, text]) => {
              const els = [...document.querySelectorAll(sel)].filter(e => e.offsetParent !== null);
              return els.find(e => (e.innerText || '').includes(text)) || null;
            }""", [sel, text])
            return h.as_element()

        # ---- today: 요약 카드 달 줄 · D-Day 제목 · 30일 안내 · 시리우스 인용
        ctx, pg, errs = open_at('#today')
        el = pg.query_selector('#heroSummary .summary-side')
        if el: shot_handle(el, '%s_today_moonrow_390.png' % prefix)
        el = pg.query_selector('#ddayRail')
        if el: shot_handle(el, '%s_today_dday_390.png' % prefix)
        el = pg.query_selector('.panel[data-dash="best"] .panel-head')
        if el: shot_handle(el, '%s_today_bestnote_390.png' % prefix)
        el = by_text(pg, '#targetList .target-item, .target-item', '시리우스')
        if el: shot_handle(el, '%s_today_sirius_390.png' % prefix)
        ctx.close()

        # ---- sites: 계절별 운영시간 카드
        ctx, pg, errs = open_at('#sites')
        el = by_text(pg, '.site-card', '계절별 18:30')
        if el: shot_handle(el, '%s_sites_hours_390.png' % prefix)
        ctx.close()

        # ---- calendar: 천왕성 충(청록색 점) · 2028 개기월식(한국 월식 + 다음 기회)
        ctx, pg, errs = open_at('#calendar')
        el = by_text(pg, '.event-item', '천왕성 충')
        if el: shot_handle(el, '%s_calendar_uranus_390.png' % prefix)
        el = by_text(pg, '.event-item', '2028.12.31 개기월식')
        if el: shot_handle(el, '%s_calendar_eclipse_390.png' % prefix)
        el = by_text(pg, '.event-item', '사분의자리 유성우 극대')
        if el: shot_handle(el, '%s_calendar_quadrantid_390.png' % prefix)
        ctx.close()

        # ---- guide: 3단계 제목
        ctx, pg, errs = open_at('#guide')
        el = pg.query_selector('#beginnerSteps article.step:nth-of-type(3)')
        if el: shot_handle(el, '%s_guide_step3_390.png' % prefix)
        ctx.close()

        # ---- science: 시상 좋은 밤 제목
        ctx, pg, errs = open_at('#science')
        el = by_text(pg, '#science details.principle', '시상 좋은 밤')
        if el: shot_handle(el, '%s_science_syzygy_390.png' % prefix)
        ctx.close()

        # ---- records: TON 618 펼친 카드(「가장 무겁다」)
        ctx, pg, errs = open_at('#records')
        pg.evaluate("""() => { const r = [...document.querySelectorAll('#records .rec-head')]
            .find(e => (e.innerText || '').includes('TON 618')); if (r) r.click(); }""")
        pg.wait_for_timeout(500)
        el = by_text(pg, '#records .rec-item, #records article, #records .rec-card', '가장 무겁다')
        if el: shot_handle(el, '%s_records_ton_390.png' % prefix)
        ctx.close()

        # ---- 20화면 전수 (390 · 1280)
        for w, h, mob in [(390, 844, True), (1280, 800, False)]:
            ctx, pg, errs = open_at('#today', w=w, h=h, mob=mob)
            for st in STATES:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(waitS)
                pg.screenshot(path=str(SHOT / ('%s_%s_%d.png' % (prefix, st, w))))
            ctx.close()
        br.close()
        if srv: srv.shutdown()
        print('done', MODE)


run()

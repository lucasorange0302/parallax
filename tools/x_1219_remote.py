#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.196 실서버 스크린샷 — Vercel · GitHub Pages (배포 뒤 v3.196)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3196_remote'); OUT.mkdir(parents=True, exist_ok=True)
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

BASES = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]


def run():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])

        def open_at(base, hash_, w=390, h=844, mob=True):
            ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', hash_,
                                        viewport=(w, h), mobile=mob, init_extra=WX_FIX)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(2500)
            return ctx, pg, errs

        def by_text(pg, sel, text):
            h = pg.evaluate_handle("""([sel, text]) => {
              const els = [...document.querySelectorAll(sel)].filter(e => e.offsetParent !== null);
              return els.find(e => (e.innerText || '').includes(text)) || null;
            }""", [sel, text])
            return h.as_element()

        def shot(pg, el, name):
            try:
                el.scroll_into_view_if_needed(); pg.wait_for_timeout(250)
                el.screenshot(path=str(OUT / name)); return
            except Exception as e:
                print('err', name, str(e)[:70])

        for tag, base in BASES:
            ctx, pg, errs = open_at(base, '#today')
            pg.screenshot(path=str(OUT / ('%s_today_390.png' % tag)))
            for sel, name, txt in [
                ('#heroSummary .summary-side', 'today_moonrow_390.png', None),
                ('#ddayRail', 'today_dday_390.png', None),
                ('.panel[data-dash="best"] .panel-head', 'today_bestnote_390.png', None),
                ('.target-item', 'today_sirius_390.png', '시리우스')]:
                el = by_text(pg, sel, txt) if txt else pg.query_selector(sel)
                if el: shot(pg, el, '%s_%s' % (tag, name))
            ctx.close()

            ctx, pg, errs = open_at(base, '#sites')
            el = by_text(pg, '.site-card', '계절별 18:30')
            if el: shot(pg, el, '%s_sites_hours_390.png' % tag)
            ctx.close()

            ctx, pg, errs = open_at(base, '#calendar')
            el = by_text(pg, '.event-item', '2028.12.31 개기월식')
            if el: shot(pg, el, '%s_calendar_eclipse_390.png' % tag)
            el = by_text(pg, '.event-item', '천왕성 충')
            if el: shot(pg, el, '%s_calendar_uranus_390.png' % tag)
            ctx.close()

            ctx, pg, errs = open_at(base, '#guide')
            el = pg.query_selector('#beginnerSteps article.step:nth-of-type(3)')
            if el: shot(pg, el, '%s_guide_step3_390.png' % tag)
            ctx.close()

            ctx, pg, errs = open_at(base, '#science')
            el = by_text(pg, '#science details.principle', '시상 좋은 밤')
            if el: shot(pg, el, '%s_science_syzygy_390.png' % tag)
            ctx.close()

            if tag == 'vercel':
                ctx, pg, errs = open_at(base, '#today', w=1280, h=800, mob=False)
                el = pg.query_selector('#ddayRail')
                if el: shot(pg, el, 'vercel_today_dday_1280.png')
                ctx.close()
                ctx, pg, errs = open_at(base, '#calendar', w=1280, h=800, mob=False)
                el = by_text(pg, '.event-item', '2028.12.31 개기월식')
                if el: shot(pg, el, 'vercel_calendar_eclipse_1280.png')
                ctx.close()
                ctx, pg, errs = open_at(base, '#sites', w=1280, h=800, mob=False)
                el = by_text(pg, '.site-card', '계절별 18:30')
                if el: shot(pg, el, 'vercel_sites_hours_1280.png')
                ctx.close()
        br.close()
        print('done')


run()

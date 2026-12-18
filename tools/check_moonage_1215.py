#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""달 나이(월령) 대조 — 사이트 계산 vs JPL DE421(skyfield) 실제 삭 이후 경과일

  사이트: Astro.moonPhase(jd).age  (황경차 ÷ 360 × 29.5306)
  기준  : 직전 삭(황경차 0°)에서 흐른 실제 시간 (skyfield almanac.moon_phases)
"""
import datetime as dt
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
from skyfield.api import load, wgs84, N, E
from skyfield import almanac

KST = dt.timezone(dt.timedelta(hours=9))
DATES = ['2026-11-29', '2026-12-01', '2026-12-05', '2026-12-09', '2026-12-12',
         '2026-12-15', '2026-12-19', '2026-12-24', '2026-12-28', '2027-01-04',
         '2027-02-01', '2027-03-15']


def ref_age(ts, eph, when):
    """직전 삭에서 흐른 실제 일수"""
    t = ts.from_datetime(when)
    tt, yy = almanac.find_discrete(ts.from_datetime(when - dt.timedelta(days=31)),
                                  ts.from_datetime(when + dt.timedelta(days=1)),
                                  almanac.moon_phases(eph))
    news = [a for a, b in zip(tt, yy) if b == 0]
    prev = max([a for a in news if a.tt <= t.tt])
    return t.tt - prev.tt


def main():
    ts = load.timescale()
    eph = load('/workspace/de421.bsp')
    srv, base = (None, '')
    srv, base = T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
            pg.wait_for_timeout(1500)
            print('%-12s %8s %8s %7s  %s' % ('날짜(12:00)', '사이트', '실제', '차이', '이름'))
            worst = 0
            for d in DATES:
                when = dt.datetime.fromisoformat(d + 'T12:00:00').replace(tzinfo=KST)
                jd = pg.evaluate("(iso) => Astro.jdFromDate(new Date(iso))", when.isoformat())
                got = pg.evaluate("(jd) => { const p = Astro.moonPhase(jd); return [p.age, p.illum, p.name]; }", jd)
                ra = ref_age(ts, eph, when)
                diff = got[0] - ra
                worst = max(worst, abs(diff))
                print('%-12s %8.2f %8.2f %+7.2f  %s (조명 %.0f%%)' % (d, got[0], ra, diff, got[2], got[1] * 100))
            print('\n최대 오차 %.2f일' % worst)
            ctx.close()
            br.close()
    finally:
        srv.shutdown()


if __name__ == '__main__':
    main()

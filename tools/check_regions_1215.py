#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""지역 목록(17 시·도 × 시·군·구) 좌표·Bortle 전수 검사 — 2026-12-15 낮 점검"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')

PROBE = r"""() => {
  const prov = document.getElementById('provinceSelect');
  const dist = document.getElementById('districtSelect');
  const list = prov ? [...prov.options] : [];
  return JSON.stringify({ n: list.length, opts: list.map(o => ({ v: o.value, t: o.text })) });
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    rows = []
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
            pg.wait_for_timeout(2000)
            info = json.loads(pg.evaluate(PROBE))
            print('시·도 %d개' % info['n'])
            for o in info['opts']:
                pg.select_option('#provinceSelect', o['v'])
                pg.wait_for_timeout(180)
                ds = pg.evaluate("() => [...document.getElementById('districtSelect').options].map(o => ({ v: o.value, t: o.text }))")
                for d in ds:
                    pg.select_option('#districtSelect', d['v'])
                    pg.wait_for_timeout(120)
                    got = json.loads(pg.evaluate(r"""() => {
                      const s = window.state || (window.OneulBam && OneulBam.state);
                      const t = (sel) => { const e = document.querySelector(sel); return e ? e.value : null; };
                      return JSON.stringify({ lat: s && s.site && s.site.lat, lon: s && s.site && s.site.lon,
                        b: s && s.site && s.site.bortle, name: s && s.site && s.site.name,
                        hero: (document.querySelector('#today .hero-date, #heroDate, .hdate') || {}).textContent || '' });
                    }"""))
                    rows.append({'prov': o['t'], 'dist': d['t'], **got})
            print('검사 %d곳' % len(rows))
            bad = [r for r in rows if not isinstance(r.get('lat'), (int, float)) or not isinstance(r.get('lon'), (int, float))
                   or not (33.0 <= r['lat'] <= 39.0 and 124.0 <= r['lon'] <= 132.5)]
            print('좌표 이상 %d' % len(bad))
            for b in bad[:10]:
                print('  ', b)
            # 같은 좌표를 쓰는 항목(복사 실수 의심)
            seen = {}
            for r in rows:
                k = (r.get('lat'), r.get('lon'))
                seen.setdefault(k, []).append(r['prov'] + ' ' + r['dist'])
            dup = {k: v for k, v in seen.items() if len(v) > 1}
            print('같은 좌표 %d묶음' % len(dup))
            for k, v in list(dup.items())[:8]:
                print('  ', k, v[:4])
            nb = [r for r in rows if not r.get('b')]
            print('Bortle 없음 %d %s' % (len(nb), [r['prov'] + ' ' + r['dist'] for r in nb[:6]]))
            print('콘솔 오류', errs[:3])
            ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()

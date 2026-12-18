#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""밤하늘 달력 칸 값 실측 — skyCal(month)"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            pg.wait_for_timeout(2500)
            for mon in ('2026-12', '2027-01'):
                r = pg.evaluate("(m) => OneulBam.skyCal(m)" if False else "(m) => window.OneulBam.skyCal(m)", mon) if False else pg.evaluate("(m) => window.OneulBam.skyCal(m)", mon)
                print('===', mon, r['label'], '|', r['note'])
                for d in r['days']:
                    print('  %s score %-4s tier %-8s pct %-5s status %-8s wx %s ev %s' % (d['date'], d['score'], d['tier'], d['pct'], d['status'], d['wx'], d['ev']))
            print('errs', errs[:3])
            ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844))
    pg.wait_for_timeout(4000)
    out = pg.evaluate("""() => {
      const cal = OneulBam.skyCal('2026-12');
      const byDate = {};
      cal.days.forEach(d => { byDate[d.date] = {illum: d.illum, score: d.score, pct: d.pct}; });
      const res = {};
      ['2026-12-21','2026-12-22','2026-12-23','2026-12-24','2026-12-25','2026-12-13','2026-12-14','2026-12-12']
        .forEach(d => {
          const ns = OneulBam.nightScore(d);
          res[d] = {cal: byDate[d], ns: {illum: Math.round(ns.illum*1000)/1000, score: ns.score, cloud: ns.cloud, wxa: ns.wxa, moonlessH: Math.round(ns.moonlessH*100)/100, darkH: Math.round(ns.darkH*100)/100}};
        });
      return res;
    }""")
    print(json.dumps(out, ensure_ascii=False, indent=1))
    ctx.close(); br.close(); srv.shutdown()

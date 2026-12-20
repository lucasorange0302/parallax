#!/usr/bin/env python3
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox']); srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}"); pg.wait_for_timeout(1800)
    print(pg.evaluate("""() => {
      const c = window.OneulBam.computeNight(); const st = window.OneulBam.state;
      const ns = window.OneulBam.nightScore(st.dateStr);
      return JSON.stringify({date:st.dateStr, time:st.timeStr, hero:c.score, night:ns.score, illumNow: +c.phase.illum.toFixed(4), illumNight: +ns.illum.toFixed(4),
        darkH: +c.darkHours.toFixed(3), nightDarkH: +ns.darkH.toFixed(3), cloud: c.cloud, nsCloud: ns.cloud, rain: c.rain, nsRain: ns.rain, moonless: c.moonlessH, nsMoonless: ns.moonlessH, wet:c.wet, nswet:ns.wet, bad:c.bad, nsbad:ns.bad});
    }"""))
    ctx.close(); srv.shutdown(); br.close()

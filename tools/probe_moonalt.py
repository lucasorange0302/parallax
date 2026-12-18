import sys, json
sys.path.insert(0,'tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, BASE = T.local_server()
with sync_playwright() as pw:
    br=pw.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#today',viewport=(390,844),mobile=True)
    out=pg.evaluate("""() => {
      const O=window.OneulBam; const rows=[];
      [['2027-01-04','04:50'],['2027-01-04','05:48'],['2026-12-05','03:48'],['2026-12-05','04:50'],
       ['2026-12-14','21:54'],['2026-12-11','18:52'],['2026-12-11','09:30']].forEach(p=>{
        O.setViewDate(p[0],p[1]); const c=O.computeNight();
        rows.push({d:p[0],t:p[1],alt:+c.moonHor.alt.toFixed(2),az:+c.moonHor.az.toFixed(1),
                   ra:+c.moonPos.raH.toFixed(3), dec:+c.moonPos.decD.toFixed(3), illum:+(c.phase.illum*100).toFixed(1)});
      });
      return rows;
    }""")
    for r in out: print(r)
    ctx.close(); br.close()
srv.shutdown()

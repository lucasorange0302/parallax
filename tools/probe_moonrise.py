import sys
sys.path.insert(0,'tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, BASE = T.local_server()
with sync_playwright() as pw:
    br=pw.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#today',viewport=(390,844),mobile=True)
    out=pg.evaluate("""() => {
      const O=window.OneulBam;
      const f=jd=>{const d=new Date((jd-2440587.5)*86400000); const k=new Date(d.getTime()+9*3600000);
        return String(k.getUTCHours()).padStart(2,'0')+':'+String(k.getUTCMinutes()).padStart(2,'0');};
      const res=[];
      ['2027-01-04','2026-12-05','2026-12-14'].forEach(ds=>{
        O.setViewDate(ds,'23:00');
        const c=O.computeNight();
        res.push({ds:ds, rise:c.night.moonRise?f(c.night.moonRise):null,
                  set:c.night.moonSet?f(c.night.moonSet):null,
                  upAtSunset:c.night.moonUpAtSunset, alt:c.moonHor.alt.toFixed(1), illum:(c.phase.illum*100).toFixed(0)});
      });
      return res;
    }""")
    for r in out: print(r)
    ctx.close(); br.close()
srv.shutdown()

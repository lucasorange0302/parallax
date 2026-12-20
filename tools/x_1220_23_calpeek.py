import json,sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG=sys.argv[1] if len(sys.argv)>1 else 'local'
SRV=None
if ARG=='local': SRV,BASE=T.local_server()
else: BASE=ARG.rstrip('/')
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#calendar',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    print(ARG, pg.evaluate("""()=>{const b=[...document.querySelectorAll('#skcGrid button.skc-day')]; const tab0=b.filter(x=>x.tabIndex===0).map(x=>x.getAttribute('data-skc')); const act=b.filter(x=>x.classList.contains('is-active')).map(x=>x.getAttribute('data-skc')); return JSON.stringify({tab0,act,today:OneulBam.state.dateStr, now:new Date().toString(), lbl:document.getElementById('skcLabel').textContent});}"""))
    ctx.close(); br.close()
if SRV: SRV.shutdown()

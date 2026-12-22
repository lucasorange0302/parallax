import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
SRV, BASE = T.local_server()
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2500)
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(600)
    r = pg.evaluate("""() => { const b=document.getElementById('liveBest'); const row=document.getElementById('liveBestRow');
      return JSON.stringify({hidden:b?b.hidden:null, rowHTML: row? row.innerHTML.slice(0,300):null, note:(document.getElementById('liveBestNote')||{}).innerText, errs: [] }); }""")
    print(r)
    print('errs', errs[:3])
    ctx.close(); br.close(); SRV.shutdown()

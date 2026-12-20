#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox']); srv, base=T.local_server()
    ctx,pg,errs=T.open_page(br,base,'mobile.html','#today',viewport=(390,844),mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1500)
    # find more menu trigger
    print(pg.evaluate("""() => {
      const m=document.getElementById('moreMenu'); if(!m) return 'no moreMenu';
      return JSON.stringify({hidden:m.hidden, html: m.innerHTML.slice(0,200), txt: m.innerText.slice(0,2000)});
    }"""))
    ctx.close(); srv.shutdown(); br.close()

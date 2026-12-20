import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE=(sys.argv[1] if len(sys.argv)>1 else '').rstrip('/')
JS="""() => { const f=document.querySelector('.krmap-foot'); const r=f.getBoundingClientRect(); const cs=getComputedStyle(f);
  return JSON.stringify({h:Math.round(r.height), w:Math.round(r.width), lh:cs.lineHeight, fs:cs.fontSize, text:f.innerText, over:Math.max(0,document.documentElement.scrollWidth-document.documentElement.clientWidth)}); }"""
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    srv,local=T.local_server(); b=BASE or local
    for path,vp,mob in [('mobile.html',(390,844),True),('mobile.html',(360,800),True),('desktop.html',(1280,800),False)]:
        ctx,pg,errs=T.open_page(br,b,path,'#sites',viewport=vp,mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        d=json.loads(pg.evaluate(JS)); print(vp[0], d['h'], d['fs'], d['lh'], 'over',d['over'])
        if vp[0]==390: print('  ', d['text'][:150])
        ctx.close()
    br.close(); srv.shutdown()

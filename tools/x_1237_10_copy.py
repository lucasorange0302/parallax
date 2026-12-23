import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG=sys.argv[1] if len(sys.argv)>1 else 'https://parallax-kr.vercel.app'
TAG=sys.argv[2] if len(sys.argv)>2 else 'before'
SRV=None
if ARG=='local': SRV,BASE=T.local_server()
else: BASE=ARG.rstrip('/')
OUT=pathlib.Path('/workspace/screenshots/v3237')
STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
JS=r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0];
  if(!vis) return '[]';
  const out=[]; const seen=new Set();
  const cands=vis.querySelectorAll('p, small, li, span, div, button, a, summary, label, h3, h4, dt, dd, figcaption');
  for(const el of cands){
    if(el.closest('[hidden]')) continue;
    if(el.closest('details:not([open])')) continue;
    const cs=getComputedStyle(el); if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0) continue;
    const r=el.getBoundingClientRect(); if(r.width<4||r.height<4) continue;
    if([...el.children].some(c=>((c.innerText||'').trim().length>0))) continue;
    const t=(el.innerText||'').replace(/\s+/g,' ').trim(); if(t.length<22) continue;
    if(seen.has(t)) continue; seen.add(t);
    out.push({tag:el.tagName,cls:String(el.className||'').slice(0,40),id:el.id||'',len:t.length,t:t});
  }
  out.sort((a,b)=>b.len-a.len);
  return JSON.stringify(out.slice(0,45));
}"""
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#today',viewport=(390,844),mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1500)
    allout={}
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s;window.scrollTo(0,0);}",st)
        pg.wait_for_timeout(850)
        # open details to include content? maybe skip to avoid huge lists
        r=json.loads(pg.evaluate(JS))
        allout[st]=r
        print('=====',st)
        for x in r:
            print(f"  {x['len']:3d} {x['tag']:6s} .{x['cls']:28s} | {x['t'][:170]}")
    # subtabs learn
    pg.evaluate("()=>{location.hash='#learn';window.scrollTo(0,0);}")
    pg.wait_for_timeout(900)
    for t in ('qna','history','lab'):
        pg.evaluate("(t)=>{const b=document.querySelector('[data-learn-tab=\\\"'+t+'\\\"]'); if(b) b.click();}",t)
        pg.wait_for_timeout(700)
        r=json.loads(pg.evaluate(JS)); allout['learn:'+t]=r
        print('===== learn:'+t)
        for x in r[:20]: print(f"  {x['len']:3d} {x['tag']:6s} .{x['cls']:28s} | {x['t'][:170]}")
    ctx.close(); br.close()
    if SRV: SRV.shutdown()
(OUT/('copy_%s.json'%TAG)).write_text(json.dumps(allout,ensure_ascii=False,indent=1),encoding='utf-8')

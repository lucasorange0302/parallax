import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG=sys.argv[1] if len(sys.argv)>1 else 'https://parallax-kr.vercel.app'
TAG=sys.argv[2] if len(sys.argv)>2 else 'before'
SRV=None
if ARG=='local': SRV,BASE=T.local_server()
else: BASE=ARG.rstrip('/')
OUT=pathlib.Path('/workspace/screenshots/v3237'); OUT.mkdir(exist_ok=True)
STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
SCAN=r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden);
  const root=vis[0]||document.body;
  const nameOf=el=>{
    let n=(el.getAttribute('aria-label')||'').trim();
    if(!n && el.getAttribute('aria-labelledby')) n=el.getAttribute('aria-labelledby').split(/\s+/).map(id=>(document.getElementById(id)||{}).innerText||'').join(' ').trim();
    if(!n && el.labels && el.labels.length) n=[...el.labels].map(l=>l.innerText).join(' ').trim();
    if(!n && el.tagName==='INPUT' && el.getAttribute('placeholder')) n='ph:'+el.getAttribute('placeholder');
    if(!n && el.tagName==='IMG') n=(el.alt||'').trim();
    if(!n && el.getAttribute('title')) n=el.getAttribute('title');
    if(!n) n=(el.innerText||'').replace(/\s+/g,' ').trim();
    if(!n && el.querySelector('img[alt]')) n=el.querySelector('img[alt]').alt;
    return n;
  };
  const bad=[]; const noalt=[];
  for(const el of root.querySelectorAll('button, a[href], [role="button"], input, select, textarea, summary, img')){
    if(el.closest('[hidden]')) continue;
    const cs=getComputedStyle(el); if(cs.display==='none'||cs.visibility==='hidden') continue;
    const r=el.getBoundingClientRect(); if(!r.width||!r.height) continue;
    if(el.tagName==='IMG'){ if(!el.hasAttribute('alt')) noalt.push({src:(el.getAttribute('src')||'').slice(0,60),cls:String(el.className||'').slice(0,24)}); continue; }
    if(el.tagName==='INPUT' && el.type==='hidden') continue;
    const n=nameOf(el);
    if(!n || n.length<1) bad.push({tag:el.tagName,type:el.type||'',id:el.id,cls:String(el.className||'').slice(0,30),html:el.outerHTML.slice(0,90)});
  }
  const ids={}; const dup=[];
  for(const el of document.querySelectorAll('[id]')){ const id=el.id; ids[id]=(ids[id]||0)+1; }
  for(const [id,n] of Object.entries(ids)) if(n>1) dup.push({id,n});
  return JSON.stringify({bad:bad.slice(0,40),nbad:bad.length,noalt:noalt.slice(0,10),nnoalt:noalt.length,dup:dup.slice(0,20),ndup:dup.length});
}"""
res={}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1500)
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;window.scrollTo(0,0);}",st)
            pg.wait_for_timeout(700 if st not in ('live','skymap','sites','spacearchive','news','catalog','learn') else 950)
            if st=='catalog':
                pg.evaluate("()=>{document.querySelectorAll('details').forEach(d=>d.open=true)}")
            r=json.loads(pg.evaluate(SCAN))
            r['errs']=errs[:2]
            res['%d:%s'%(w,st)]=r
            if r['nbad'] or r['nnoalt'] or r['ndup']:
                print(w,st,'bad',r['nbad'],'noalt',r['nnoalt'],'dup',r['ndup'],json.dumps(r['bad'][:4],ensure_ascii=False)[:400],json.dumps(r['noalt'][:3],ensure_ascii=False)[:200],json.dumps(r['dup'][:5],ensure_ascii=False))
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
(OUT/('a11y_%s.json'%TAG)).write_text(json.dumps(res,ensure_ascii=False,indent=1),encoding='utf-8')
print('done', sum(v['nbad'] for v in res.values()), sum(v['nnoalt'] for v in res.values()), sum(v['ndup'] for v in res.values()))

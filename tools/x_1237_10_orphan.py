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
ORPHAN=r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '[]';
  const out=[];
  const sel='p, h1, h2, h3, h4, li, .section-sub, .panel-foot, .note, .muted';
  vis.querySelectorAll(sel).forEach(el=>{
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('button')) return;
    if (el.querySelector('p,h1,h2,h3,h4,div,ul,ol,table')) return;
    const txt=(el.innerText||'').replace(/\s+/g,' ').trim(); if(txt.length<18) return;
    const r=el.getBoundingClientRect(); if(r.width<40||r.height<10) return;
    const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT); const words=[]; let node;
    while((node=walker.nextNode())){ const s=node.nodeValue||''; if(!s.trim()) continue; const re=/\S+/g; let m;
      while((m=re.exec(s))){ const rg=document.createRange(); rg.setStart(node,m.index); rg.setEnd(node,m.index+m[0].length);
        const rr=rg.getBoundingClientRect(); if(rr.width<1||rr.height<1) continue; words.push({t:m[0],x:rr.left,y:rr.top,r:rr.right}); } }
    if(words.length<3) return;
    const lines=[]; words.forEach(w=>{ let l=lines.find(l=>Math.abs(l.y-w.y)<3); if(!l){ l={y:w.y,words:[]}; lines.push(l);} l.words.push(w); });
    if(lines.length<2) return;
    lines.forEach(l=>{ l.x=Math.min(...l.words.map(w=>w.x)); l.r=Math.max(...l.words.map(w=>w.r)); });
    const last=lines[lines.length-1]; const ratio=(last.r-last.x)/Math.max(...lines.map(l=>l.r-l.x));
    if(last.words.length===1 || ratio<0.22){ out.push({tag:el.tagName, cls:String(el.className||'').slice(0,30), id:el.id||'', ratio:+ratio.toFixed(2), nw:last.words.length, last:last.words.map(w=>w.t).join(' ').slice(0,30), t:txt.slice(0,60)}); }
  });
  return JSON.stringify(out);
}"""
res={}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(360,800,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1500)
        rows=[]
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;}",st)
            pg.wait_for_timeout(650 if st not in ('live','skymap','sites','spacearchive','news','board') else 1100)
            r=json.loads(pg.evaluate(ORPHAN))
            if r:
                rows.append({'st':st,'items':r})
                print(w,st,len(r),json.dumps(r[:8],ensure_ascii=False)[:800])
        res['%d'%w]=rows
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
(OUT/('orphan_%s.json'%TAG)).write_text(json.dumps(res,ensure_ascii=False,indent=1),encoding='utf-8')
print('TOTAL', {k:sum(len(x['items']) for x in v) for k,v in res.items()})

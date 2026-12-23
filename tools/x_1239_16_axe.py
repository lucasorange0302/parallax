import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG=sys.argv[1] if len(sys.argv)>1 else 'https://parallax-kr.vercel.app'
TAG=sys.argv[2] if len(sys.argv)>2 else 'before'
SRV=None
if ARG=='local': SRV,BASE=T.local_server()
else: BASE=ARG.rstrip('/')
OUT=pathlib.Path('/workspace/screenshots/v3239'); OUT.mkdir(exist_ok=True)
AXE=pathlib.Path('/workspace/tools-out/axe.min.js').read_text(encoding='utf-8')
STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
res={}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1500)
        pg.add_script_tag(content=AXE)
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;window.scrollTo(0,0);}",st)
            pg.wait_for_timeout(750 if st not in ('live','skymap','sites','spacearchive','news','catalog','learn','board') else 1100)
            r=json.loads(pg.evaluate("""async () => {
              const r = await axe.run(document, {resultTypes:['violations']});
              return JSON.stringify(r.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,n:v.nodes.length,
                nodes:v.nodes.slice(0,4).map(n=>({target:n.target.slice(0,3),html:(n.html||'').slice(0,140),summary:(n.failureSummary||'').slice(0,160)}))})));
            }"""))
            if r:
                res['%d:%s'%(w,st)]=r
                print(w,st,[(v['id'],v['impact'],v['n']) for v in r], json.dumps(r[0]['nodes'][:2],ensure_ascii=False)[:350])
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()
(OUT/('axe_%s.json'%TAG)).write_text(json.dumps(res,ensure_ascii=False,indent=1),encoding='utf-8')
from collections import Counter
c=Counter()
for v in res.values():
    for x in v: c[(x['id'],x['impact'])]+=x['n']
print('TOTAL', c.most_common())
print('groups', len(res))

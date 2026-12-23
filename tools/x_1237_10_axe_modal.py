import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG=sys.argv[1] if len(sys.argv)>1 else 'https://parallax-kr.vercel.app'
SRV=None
if ARG=='local': SRV,BASE=T.local_server()
else: BASE=ARG.rstrip('/')
OUT=pathlib.Path('/workspace/screenshots/v3237')
AXE=pathlib.Path('/workspace/tools-out/axe.min.js').read_text(encoding='utf-8')
CASES={
 'newsModal':("()=>{location.hash='#news';window.scrollTo(0,0);}",900,"()=>{const c=document.querySelector('.news-card');if(c)c.click();}",600),
 'objModal':("()=>{}",200,"()=>{try{OneulBam.openObject('m42')}catch(e){}}",800),
 'nightCard':("()=>{}",200,"()=>{try{NightCard.open()}catch(e){}}",800),
 'myskyForm':("()=>{location.hash='#mysky';}",1000,"()=>{try{SkyBoard.form()}catch(e){}}",700),
 'licenses':("()=>{}",200,"()=>{const b=document.querySelector('[data-lic-open]');if(b)b.click();}",700),
 'share':("()=>{}",200,"()=>{const b=document.querySelector('[data-share-open]');if(b)b.click();}",600),
 'boardPost':("()=>{location.hash='#board';}",1100,"()=>{const b=[...document.querySelectorAll('#board button')].find(x=>/글쓰기|새 글|작성/.test(x.innerText||''));if(b)b.click();}",700),
 'cookie':("()=>{}",200,"()=>{try{SpaceUI.openCookie()}catch(e){}}",700),
 'ai':("()=>{}",200,"()=>{try{SpaceUI.openAI()}catch(e){}}",700),
 'feedback':("()=>{}",200,"()=>{try{Feedback.open()}catch(e){}}",700),
 'spaceModal':("()=>{location.hash='#spacearchive';}",1200,"()=>{const c=document.querySelector('[data-sa-open]');if(c)c.click();}",700),
}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for name,(pre,w1,act,w2) in CASES.items():
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#today',viewport=(390,844),mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1400)
        pg.evaluate(pre); pg.wait_for_timeout(w1)
        pg.evaluate(act); pg.wait_for_timeout(w2)
        pg.add_script_tag(content=AXE)
        r=json.loads(pg.evaluate("""async()=>{const r=await axe.run(document,{resultTypes:['violations']});return JSON.stringify(r.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,nodes:v.nodes.slice(0,3).map(n=>({target:n.target.slice(0,2),html:(n.html||'').slice(0,120)}))})));}"""))
        print(name, [(v['id'],v['impact'],v['n']) for v in r], json.dumps(r[:1],ensure_ascii=False)[:400] if r else '')
        ctx.close()
    br.close()
    if SRV: SRV.shutdown()

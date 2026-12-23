import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
AXE=pathlib.Path('/workspace/tools-out/axe.min.js').read_text(encoding='utf-8')
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for st, act in [
      ('notices', "()=>{document.querySelectorAll('#ntList .nt-card').forEach(c=>c.removeAttribute('role'));}"),
      ('board', "()=>{document.querySelectorAll('#bdList .bd-post').forEach(c=>{c.removeAttribute('role');});}"),
      ('news', "()=>{document.querySelectorAll('.news-card').forEach(c=>{c.removeAttribute('role');});}"),
      ('catalog', "()=>{document.querySelectorAll('.obj-card').forEach(c=>{c.removeAttribute('role');});}"),
      ('today', "()=>{document.querySelectorAll('.target-item').forEach(c=>{c.removeAttribute('role');});}"),
    ]:
        ctx,pg,errs=T.open_page(br,BASE,'desktop.html','#today',viewport=(1280,800),mobile=False)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1400)
        pg.evaluate("(s)=>{location.hash='#'+s;}",st)
        pg.wait_for_timeout(1200)
        pg.evaluate(act); pg.wait_for_timeout(200)
        pg.add_script_tag(content=AXE)
        r=json.loads(pg.evaluate("""async()=>{const r=await axe.run(document,{resultTypes:['violations']});return JSON.stringify(r.violations.filter(v=>!['meta-viewport','page-has-heading-one'].includes(v.id)).map(v=>({id:v.id,n:v.nodes.length,ex:v.nodes.slice(0,1).map(n=>n.html.slice(0,100))})));}"""))
        print('===',st,json.dumps(r,ensure_ascii=False)[:600])
        ctx.close()
    br.close()

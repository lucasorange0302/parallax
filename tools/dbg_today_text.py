import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright
BASE=(sys.argv[1] if len(sys.argv)>1 else 'https://parallax-kr.vercel.app').rstrip('/')
UA=('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
with sync_playwright() as pw:
    br=pw.chromium.launch(); ctx=br.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,locale='ko-KR',timezone_id='Asia/Seoul',user_agent=UA,service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1')}catch(e){}")
    pg=ctx.new_page(); pg.goto(BASE+'/mobile.html#today',wait_until='load'); pg.wait_for_timeout(2500)
    pg.evaluate("()=>{['bwSplash','bwWelcome'].forEach(id=>{const e=document.getElementById(id);if(e)document.body.removeChild(e)});document.querySelectorAll('.bww-back').forEach(e=>e.remove());const c=document.getElementById('cookieFloat');if(c)c.style.display='none';}")
    pg.wait_for_timeout(500)
    for sel in ['#tonightSummary','#tonightScore','#planetTable','#tonightTargets','#shareCard']:
        el=pg.query_selector(sel)
        print('###',sel, (el.inner_text()[:800] if el else 'NONE'))
    print('### obs note', pg.evaluate("()=>{const e=[...document.querySelectorAll('*')].find(x=>x.children.length===0&&x.textContent.includes('관측지수'));return e?e.parentElement.innerText.slice(0,500):''}"))
    pg.evaluate("()=>{const e=document.getElementById('tonightSummary');if(e)e.scrollIntoView({block:'center'})}"); pg.wait_for_timeout(400)
    pg.screenshot(path='/workspace/screenshots/evening1209/today-summary-390.png')
    br.close()

import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright
BASE=(sys.argv[1] if len(sys.argv)>1 else 'https://parallax-kr.vercel.app').rstrip('/')
UA=('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
with sync_playwright() as pw:
    br=pw.chromium.launch(); ctx=br.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,locale='ko-KR',timezone_id='Asia/Seoul',user_agent=UA,service_workers='block')
    ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1')}catch(e){}")
    pg=ctx.new_page(); pg.goto(BASE+'/mobile.html#today',wait_until='load'); pg.wait_for_timeout(2500)
    out=pg.evaluate("""()=>{
      const rows=[...document.querySelectorAll('#planetTable tbody tr')].map(tr=>[...tr.children].map(td=>td.textContent.trim()));
      const sun=document.querySelector('#sunMoonCard')?.innerText||'';
      const head=document.querySelector('#tonightHead')?.innerText||document.querySelector('#today .sum, #today')?.innerText.slice(0,300)||'';
      const t=document.querySelector('#selTime')?.value; const d=document.querySelector('#selDate')?.value;
      return {rows, t, d, head: head.slice(0,300)};
    }""")
    print(json.dumps(out, ensure_ascii=False, indent=1)[:2500])
    br.close()

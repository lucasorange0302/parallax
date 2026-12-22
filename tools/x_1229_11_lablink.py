import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, 'https://parallax-kr.vercel.app', 'mobile.html', '#lab', viewport=(390,844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1800)
    r = pg.evaluate("""() => {
      const out=[];
      for (const a of document.querySelectorAll('section[data-view="lab"] a')) {
        const r=a.getBoundingClientRect(); if(!r.width||!r.height) continue;
        out.push({html:a.outerHTML.slice(0,300), w:Math.round(r.width), h:Math.round(r.height), l:Math.round(r.left), t:Math.round(r.top), href:a.getAttribute('href'), txt:a.innerText.trim().slice(0,30)});
      }
      return out;
    }""")
    for x in r: print(json.dumps(x, ensure_ascii=False)[:500])
    # also which lab anchor has 44x44 and no name
    r2 = pg.evaluate("""() => [...document.querySelectorAll('section[data-view="lab"] a')].filter(a=>{const r=a.getBoundingClientRect(); return r.width>=43 && r.width<=45 && r.height>=43 && r.height<=45;}).map(a=>({html:a.outerHTML.slice(0,400), parent:a.parentElement.outerHTML.slice(0,300)}))""")
    print('44x44:', json.dumps(r2, ensure_ascii=False)[:1500])
    ctx.close(); br.close()

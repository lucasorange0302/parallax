import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#today',viewport=(390,844),mobile=True,init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    print(pg.evaluate("""() => { const f=[...document.querySelectorAll('.flag')].filter(e=>e.innerText.trim()==='낮').slice(0,1)[0]; if(!f) return 'no flag'; const cs=getComputedStyle(f); let n=f, bg='';
      while(n){ const c=getComputedStyle(n).backgroundColor; if(c && c!=='rgba(0, 0, 0, 0)') { bg=bg+' | '+n.className+':'+c; } n=n.parentElement; }
      return JSON.stringify({t:f.innerText, color:cs.color, fs:cs.fontSize, fw:cs.fontWeight, cls:f.className, bg:bg.slice(0,400)}); }"""))
    pg.evaluate("location.hash='#catalog'"); pg.wait_for_timeout(1000)
    print(pg.evaluate("""() => { const e=document.querySelector('.cat-tab.is-active .cat-tab-num'); if(!e) return 'none'; const cs=getComputedStyle(e); return JSON.stringify({t:e.innerText, color:cs.color, bg:cs.backgroundColor, fs:cs.fontSize, parent:getComputedStyle(e.parentElement).backgroundColor, pcol:getComputedStyle(e.parentElement).color}); }"""))
    ctx.close()
    ctx,pg,errs=T.open_page(br,BASE,'desktop.html','#catalog',viewport=(1280,800),mobile=False,init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    print('1280', pg.evaluate("""() => [...document.querySelectorAll('.cat-tab-num')].map(e=>{const cs=getComputedStyle(e); return [e.innerText, cs.color, cs.backgroundColor, getComputedStyle(e.parentElement).backgroundColor]}).slice(0,4)"""))
    ctx.close(); br.close()

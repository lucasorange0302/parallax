import sys
sys.path.insert(0,'tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, BASE = T.local_server()
OUT='/workspace/screenshots/v3132'
import os; os.makedirs(OUT, exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(args=['--no-sandbox','--force-device-scale-factor=1'])
    for w,h,path,mob,tag in [(360,800,'mobile.html',True,'p360'),(390,844,'mobile.html',True,'p390'),
                             (768,1024,'mobile.html',True,'t768'),(1280,800,'desktop.html',False,'d1280')]:
        ctx,pg,errs=T.open_page(br,BASE,path,'#calendar',viewport=(w,h),mobile=mob)
        pg.wait_for_timeout(2200)
        pg.evaluate("""()=>{['bwSplash','bwWelcome'].forEach(id=>{const e=document.getElementById(id);if(e)e.remove();});
          document.querySelectorAll('.first-visit button').forEach(b=>{if((b.textContent||'').indexOf('계속')>=0)b.click();});
          const ck=document.querySelector('.cookie-float,#cookieFloat'); if(ck) ck.style.display='none';}""")
        pg.wait_for_timeout(300)
        el=pg.query_selector('#skyCalPanel')
        el.screenshot(path='%s/cal-%s.png'%(OUT,tag))
        m=pg.evaluate("""() => {
          const g=document.getElementById('skcGrid');
          const cells=[...g.querySelectorAll('button.skc-day')];
          const over=cells.filter(c=>c.scrollWidth>c.clientWidth+1).length;
          const st=cells.map(c=>({t:c.querySelector('.skc-pct').textContent, w:Math.round(c.querySelector('.skc-pct').scrollWidth), cw:Math.round(c.clientWidth)}));
          return {n:cells.length, over, widest:st.sort((a,b)=>b.w-a.w)[0], docOv: document.documentElement.scrollWidth-document.documentElement.clientWidth};
        }""")
        print(tag, m, errs[:2])
        ctx.close()
    br.close()
srv.shutdown()

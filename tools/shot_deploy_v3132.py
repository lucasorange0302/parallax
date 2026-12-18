import sys, os
sys.path.insert(0,'tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv)>1 else 'https://parallax-kr.vercel.app').rstrip('/')
OUT='/workspace/screenshots/v3132'; os.makedirs(OUT, exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(args=['--no-sandbox','--force-device-scale-factor=1'])
    for w,h,path,mob,tag in [(360,800,'mobile.html',True,'p360'),(390,844,'mobile.html',True,'p390'),
                             (768,1024,'mobile.html',True,'t768'),(1280,800,'desktop.html',False,'d1280')]:
        ctx,pg,errs=T.open_page(br,BASE,path,'#calendar',viewport=(w,h),mobile=mob)
        pg.wait_for_timeout(2400)
        pg.evaluate("""()=>{['bwSplash','bwWelcome'].forEach(id=>{const e=document.getElementById(id);if(e)e.remove();});
          document.querySelectorAll('.first-visit button').forEach(b=>{if((b.textContent||'').indexOf('계속')>=0)b.click();});
          document.querySelectorAll('.loc-prompt, #locPrompt').forEach(e=>e.remove());
          const ck=document.querySelector('.cookie-float,#cookieFloat'); if(ck) ck.style.display='none';}""")
        pg.wait_for_timeout(300)
        pg.query_selector('#skyCalPanel').screenshot(path='%s/deploy-cal-%s.png'%(OUT,tag))
        print(tag, 'ok', errs[:1])
        ctx.close()
    # 레드라이트
    ctx,pg,_=T.open_page(br,BASE,'mobile.html','#calendar',viewport=(390,844),mobile=True)
    pg.wait_for_timeout(2000); pg.evaluate("()=>document.body.classList.add('red')"); pg.wait_for_timeout(300)
    pg.query_selector('#skyCalPanel').screenshot(path='%s/deploy-cal-p390-red.png'%OUT)
    ctx.close()
    br.close()

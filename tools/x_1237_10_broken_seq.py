import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1400)
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;window.scrollTo(0,0);}",st)
            pg.wait_for_timeout(700 if st not in ('live','skymap','sites','spacearchive','news','catalog','learn') else 950)
            if st in ('spacearchive','notices','lab'):
                b=pg.evaluate("()=>[...document.querySelectorAll('img')].filter(i=>i.complete&&i.naturalWidth===0&&i.getAttribute('src')).map(i=>({src:i.getAttribute('src').slice(0,90),cls:i.className,hidden:!!i.closest('[hidden]'),vis:i.getBoundingClientRect().width,disp:getComputedStyle(i).display}))")
                print(w,st,b[:5],len(b))
        ctx.close()
    br.close()

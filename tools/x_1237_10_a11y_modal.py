import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
SCAN=r"""() => {
  const visEl=e=>{ if(!e) return false; let n=e; while(n&&n!==document.body){ if(n.hidden||n.getAttribute('aria-hidden')==='true') return false; n=n.parentElement;} const cs=getComputedStyle(e); if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0) return false; const r=e.getBoundingClientRect(); return r.width>0&&r.height>0; };
  const nameOf=el=>{
    let n=(el.getAttribute('aria-label')||'').trim();
    if(!n && el.getAttribute('aria-labelledby')) n=el.getAttribute('aria-labelledby').split(/\s+/).map(id=>(document.getElementById(id)||{}).innerText||'').join(' ').trim();
    if(!n && el.labels && el.labels.length) n=[...el.labels].map(l=>l.innerText).join(' ').trim();
    if(!n && el.getAttribute('placeholder')) n='ph:'+el.getAttribute('placeholder');
    if(!n && el.tagName==='IMG') n=(el.alt||'').trim();
    if(!n && el.getAttribute('title')) n=el.getAttribute('title');
    if(!n) n=(el.innerText||'').replace(/\s+/g,' ').trim();
    if(!n && el.querySelector('img[alt]')) n=el.querySelector('img[alt]').alt;
    return n;
  };
  const bad=[], noalt=[];
  for(const el of document.querySelectorAll('button, a[href], [role="button"], input, select, textarea, summary, img')){
    if(!visEl(el)) continue;
    if(el.closest('section[data-view][hidden]')) continue;
    if(el.tagName==='IMG'){ if(!el.hasAttribute('alt')) noalt.push({src:(el.getAttribute('src')||'').slice(0,60)}); continue; }
    if(el.tagName==='INPUT' && (el.type==='hidden'||el.type==='range')) continue;
    const n=nameOf(el);
    if(!n) bad.push({tag:el.tagName,type:el.type||'',id:el.id,cls:String(el.className||'').slice(0,26),html:el.outerHTML.slice(0,100)});
  }
  return JSON.stringify({bad,noalt});
}"""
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
}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for name,(pre,w1,act,w2) in CASES.items():
        ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#today',viewport=(390,844),mobile=True)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1400)
        pg.evaluate(pre); pg.wait_for_timeout(w1)
        pg.evaluate(act); pg.wait_for_timeout(w2)
        r=json.loads(pg.evaluate(SCAN))
        print(name,'bad',len(r['bad']),'noalt',len(r['noalt']),json.dumps(r['bad'][:5],ensure_ascii=False)[:500],json.dumps(r['noalt'][:3],ensure_ascii=False)[:200])
        ctx.close()
    br.close()

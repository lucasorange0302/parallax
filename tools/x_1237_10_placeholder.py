import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
ARG=sys.argv[1] if len(sys.argv)>1 else 'https://parallax-kr.vercel.app'
TAG=sys.argv[2] if len(sys.argv)>2 else 'before'
SRV=None
if ARG=='local': SRV,BASE=T.local_server()
else: BASE=ARG.rstrip('/')
OUT=pathlib.Path('/workspace/screenshots/v3237'); OUT.mkdir(exist_ok=True)
STATES=['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
JS=r"""() => {
  const parse = s => { const m=(s||'').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/); return m?{r:+m[1],g:+m[2],b:+m[3],a:m[4]===undefined?1:+m[4]}:null; };
  const lum = c => { const f=v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4);}; return 0.2126*f(c.r)+0.7152*f(c.g)+0.0722*f(c.b); };
  const mix = (fg,bg)=>({r:fg.r*fg.a+bg.r*(1-fg.a),g:fg.g*fg.a+bg.g*(1-fg.a),b:fg.b*fg.a+bg.b*(1-fg.a),a:1});
  const ratio=(a,b)=>{const l1=lum(a),l2=lum(b);return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05);};
  const bgOf=el=>{let n=el,stack=[];while(n&&n!==document.documentElement){const c=parse(getComputedStyle(n).backgroundColor);if(c&&c.a>0.02)stack.push(c);if(c&&c.a>=0.99)break;n=n.parentElement;}stack.reverse();let base={r:6,g:8,b:14,a:1};stack.forEach(c=>{base=mix(c,base);});return base;};
  const out=[];
  for(const el of document.querySelectorAll('input, textarea')){
    if(el.closest('[hidden]')) continue;
    const cs=getComputedStyle(el); if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0) continue;
    const r=el.getBoundingClientRect(); if(!r.width||!r.height) continue;
    const ph=getComputedStyle(el,'::placeholder'); if(!ph) continue;
    const col=parse(ph.color); if(!col) continue;
    const bg=bgOf(el); const fg=col.a<1?mix(col,bg):col;
    const cr=ratio(fg,bg);
    const fs=parseFloat(ph.fontSize||cs.fontSize); const fw=parseInt(ph.fontWeight||cs.fontWeight,10)||400;
    const need=(fs>=18.66||(fs>=14&&fw>=700))?3.0:4.5;
    if(cr<need-0.02) out.push({id:el.id,tag:el.tagName,cls:String(el.className||'').slice(0,24),ph:(el.getAttribute('placeholder')||'').slice(0,28),cr:+cr.toFixed(2),need,color:ph.color,op:ph.opacity,fs:Math.round(fs*10)/10,bg:`rgb(${Math.round(bg.r)},${Math.round(bg.g)},${Math.round(bg.b)})`});
  }
  return JSON.stringify(out);
}"""
res={}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    for red in (False,True):
        init="try{localStorage.setItem('ob.red','1');}catch(e){}" if red else ""
        for w,h,mob in [(390,844,True),(1280,800,False)]:
            ctx,pg,errs=T.open_page(br,BASE,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob,init_extra=init)
            pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
            pg.wait_for_timeout(1600)
            for st in STATES:
                pg.evaluate("(s)=>{location.hash='#'+s;window.scrollTo(0,0);}",st)
                pg.wait_for_timeout(750 if st not in ('live','skymap','sites','spacearchive','news','catalog','learn') else 950)
                r=json.loads(pg.evaluate(JS))
                if r:
                    res['%s:%d:%s'%('red' if red else 'norm',w,st)]=r
                    print('red' if red else 'norm',w,st,len(r),json.dumps(r[:6],ensure_ascii=False)[:800])
            ctx.close()
    br.close()
    if SRV: SRV.shutdown()
(OUT/('placeholder_%s.json'%TAG)).write_text(json.dumps(res,ensure_ascii=False,indent=1),encoding='utf-8')
print('done', sum(len(v) for v in res.values()), 'groups', len(res))

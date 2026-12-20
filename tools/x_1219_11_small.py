#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = [];
  vis.querySelectorAll('button, a[href], [role=button], summary, select').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (r.height < 30 || r.width < 30) {
      const t = (el.innerText || el.getAttribute('aria-label') || el.getAttribute('title') || '').replace(/\s+/g, ' ').trim().slice(0, 26);
      const par = getComputedStyle(el.parentElement).display;
      out.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 34), w: Math.round(r.width*10)/10, h: Math.round(r.height*10)/10, t, par});
    }
  });
  return JSON.stringify(out);
}"""
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox']); srv, base=T.local_server()
    for w,h,mob in [(390,844,True),(1280,800,False)]:
        ctx,pg,errs=T.open_page(br,base,'mobile.html' if mob else 'desktop.html','#today',viewport=(w,h),mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1500)
        agg={}
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s}", st)
            pg.wait_for_timeout(650 if st not in ('live','skymap','sites','spacearchive','news') else 1200)
            for x in json.loads(pg.evaluate(JS)):
                k=(x['tag'],x['cls'],x['t'][:20],x['w'],x['h'])
                if k not in agg: agg[k]={**x,'st':[st]}
                elif st not in agg[k]['st']: agg[k]['st'].append(st)
        print('\n===', w, len(agg))
        for v in sorted(agg.values(), key=lambda x:(x['h'],x['w'])):
            print('  %sx%s %s .%s [%s] %r par=%s' % (v['w'],v['h'],v['tag'],v['cls'],','.join(v['st'][:3]),v['t'],v['par']))
        ctx.close()
    srv.shutdown(); br.close()

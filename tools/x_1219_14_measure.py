#!/usr/bin/env python3
import sys, pathlib, json, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

LINKS = """(sel) => [...document.querySelectorAll(sel)].filter(e => { if (e.closest('[hidden]')) return false; const r=e.getBoundingClientRect(); return r.width>2 && r.height>2; }).map(e => {
  const r=e.getBoundingClientRect(), cs=getComputedStyle(e), af=getComputedStyle(e,'::after');
  return {t:(e.innerText||'').trim().slice(0,16), w:Math.round(r.width*10)/10, h:Math.round(r.height*10)/10,
    top:Math.round(r.top*10)/10, bottom:Math.round(r.bottom*10)/10,
    deco:cs.textDecorationLine, afterH:af.height, afterPos:af.position,
    afterTop: af.top, afterLeft: af.left, afterRight: af.right};
});"""

HITTEST = """(sel) => [...document.querySelectorAll(sel)].filter(e => { if (e.closest('[hidden]')) return false; const r=e.getBoundingClientRect(); return r.width>2 && r.height>2; }).map(e => {
  const r=e.getBoundingClientRect(); const cx=r.left+r.width/2;
  const el1=document.elementFromPoint(cx, r.top-4), el2=document.elementFromPoint(cx, r.bottom+4);
  e.scrollIntoView({block:'center', behavior:'instant'}); const rr=e.getBoundingClientRect(); const cx2=rr.left+rr.width/2;
  const ok = x => !!x && (x===e || e.contains(x));
  let top=rr.top, bot=rr.bottom;
  for (let y=rr.top-0.5; y>rr.top-20; y-=0.5) { const x=document.elementFromPoint(cx2,y); if (ok(x)) top=y; else break; }
  for (let y=rr.bottom+0.5; y<rr.bottom+20; y+=0.5) { const x=document.elementFromPoint(cx2,y); if (ok(x)) bot=y; else break; }
  return {t:(e.innerText||'').trim().slice(0,16), h:Math.round(rr.height*10)/10, hitH:Math.round((bot-top)*10)/10, topHit: rr.top-top, botHit: bot-rr.bottom};
});"""

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if REMOTE else T.local_server()
    for w,h,mob in [(360,800,True),(390,844,True),(1280,800,False)]:
        print('\n==== %dx%d ====' % (w,h))
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w,h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}"); pg.wait_for_timeout(1600)
        # today link-btn / src-link
        for sel in ['.link-btn', '.src-link']:
            print(' today', sel, json.dumps(pg.evaluate(LINKS, sel), ensure_ascii=False)[:300])
            print('   hit', json.dumps(pg.evaluate(HITTEST, sel), ensure_ascii=False)[:200])
        pg.evaluate("location.hash='#guide'"); pg.wait_for_timeout(800)
        for sel in ['.step p a', '.step .inline-link']:
            print(' guide', sel, json.dumps(pg.evaluate(LINKS, sel), ensure_ascii=False)[:400])
            print('   hit', json.dumps(pg.evaluate(HITTEST, sel), ensure_ascii=False)[:200])
        pg.evaluate("location.hash='#calendar'"); pg.wait_for_timeout(900)
        print(' cal .source-list a', json.dumps(pg.evaluate(LINKS, '.source-list a'), ensure_ascii=False)[:300])
        print('   hit', json.dumps(pg.evaluate(HITTEST, '.source-list a'), ensure_ascii=False)[:200])
        pg.evaluate("location.hash='#lab'"); pg.wait_for_timeout(900)
        print(' lab .explain p a', json.dumps(pg.evaluate(LINKS, '.explain p a'), ensure_ascii=False)[:300])
        print('   hit', json.dumps(pg.evaluate(HITTEST, '.explain p a'), ensure_ascii=False)[:200])
        pg.evaluate("location.hash='#today'"); pg.wait_for_timeout(1500)
        try: pg.wait_for_selector('#cloudChart .cc-sc', timeout=8000)
        except Exception: pass
        cc = json.loads(pg.evaluate("""() => { const g=document.querySelector('.cc-scores'); if(!g) return 'null'; const cs=getComputedStyle(g); const ks=[...g.children].map(e=>e.getBoundingClientRect());
          const over = Math.max(0, g.scrollWidth-g.clientWidth), doc = Math.max(0, document.documentElement.scrollWidth-document.documentElement.clientWidth);
          const cg=document.querySelector('.cc-cols'); const c0=cg?cg.children[0].getBoundingClientRect():null;
          return JSON.stringify({gap:cs.gap, w:+ks[0].width.toFixed(2), h:+ks[0].height, n:ks.length, over, doc, barW:c0?+c0.width.toFixed(2):null, barGap:cg?getComputedStyle(cg).gap:null}); }"""))
        print(' cc-scores', cc)
        # search boxes
        if mob:
            pg.evaluate("location.hash='#catalog'"); pg.wait_for_timeout(700)
            bb = json.loads(pg.evaluate("() => { const r=document.querySelector('#catalog .search-box').getBoundingClientRect(); return JSON.stringify({x:r.left+r.width/2, y:r.top+4, h:r.height}); }"))
            pg.evaluate("document.activeElement && document.activeElement.blur()")
            pg.mouse.click(bb['x'], bb['y']); pg.wait_for_timeout(200)
            print(' catalog search top-click focused:', pg.evaluate("() => document.activeElement && document.activeElement.id"))
            pg.evaluate("document.activeElement && document.activeElement.blur(); location.hash='#glossary'"); pg.wait_for_timeout(700)
            bb = json.loads(pg.evaluate("() => { const r=document.querySelector('#glossary .search-box').getBoundingClientRect(); return JSON.stringify({x:r.left+r.width/2, y:r.top+4}); }"))
            pg.mouse.click(bb['x'], bb['y']); pg.wait_for_timeout(200)
            print(' glossary search top-click focused:', pg.evaluate("() => document.activeElement && document.activeElement.id"))
        else:
            pg.evaluate("location.hash='#catalog'"); pg.wait_for_timeout(700)
            bb = json.loads(pg.evaluate("() => { const r=document.querySelector('#catalog .search-box').getBoundingClientRect(); return JSON.stringify({x:r.left+r.width/2, y:r.top+4, h:r.height}); }"))
            pg.evaluate("document.activeElement && document.activeElement.blur()")
            pg.mouse.click(bb['x'], bb['y']); pg.wait_for_timeout(200)
            print(' catalog search top-click focused:', pg.evaluate("() => document.activeElement && document.activeElement.id"), bb)
            pg.evaluate("document.activeElement && document.activeElement.blur(); location.hash='#glossary'"); pg.wait_for_timeout(700)
            bb = json.loads(pg.evaluate("() => { const r=document.querySelector('#glossary .search-box').getBoundingClientRect(); return JSON.stringify({x:r.left+r.width/2, y:r.top+4}); }"))
            pg.mouse.click(bb['x'], bb['y']); pg.wait_for_timeout(200)
            print(' glossary search top-click focused:', pg.evaluate("() => document.activeElement && document.activeElement.id"))
        ctx.close()
    if srv: srv.shutdown()
    br.close()

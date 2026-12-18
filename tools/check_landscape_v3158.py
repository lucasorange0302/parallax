import json, sys
sys.path.insert(0, 'tools')
import test_v38 as T
from playwright.sync_api import sync_playwright

Q = r"""()=>{
 const q=s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();
   return {x:Math.round(r.x),y:Math.round(r.y),w:Math.round(r.width),h:Math.round(r.height),b:Math.round(r.bottom),r:Math.round(r.right)};};
 const btns=[...document.querySelectorAll('.live-zoom > *')].map(e=>{const r=e.getBoundingClientRect();
   return {id:e.id||e.className, x:Math.round(r.x),y:Math.round(r.y),w:Math.round(r.width),h:Math.round(r.height)};});
 const ix=(a,b)=>!a||!b?0:Math.max(0,Math.min(a.r,b.r)-Math.max(a.x,b.x))*Math.max(0,Math.min(a.b,b.b)-Math.max(a.y,b.y));
 const zoom=q('.live-zoom'), sensor=q('#liveSensorChip'), deep=q('#liveDeepChip'), card=q('#liveCenterCard'), quick=q('.live-quick');
 const off=btns.filter(b=>b.y<0||b.x<0||b.x+b.w>innerWidth+0.5||b.y+b.h>innerHeight+0.5);
 return {vw:innerWidth,vh:innerHeight,zoom:zoom,btns:btns,off:off,
   hit:{zoom_sensor:ix(zoom,sensor),zoom_deep:ix(zoom,deep),zoom_card:ix(zoom,card),zoom_quick:ix(zoom,quick)}};
}"""

BASE = (sys.argv[1] if len(sys.argv) > 1 else '')
DEVS = [(390, 844, 'mobile.html', True), (360, 800, 'mobile.html', True),
        (844, 390, 'mobile.html', True), (740, 360, 'mobile.html', True),
        (667, 375, 'mobile.html', True), (932, 430, 'mobile.html', True),
        (1280, 800, 'desktop.html', False), (1024, 768, 'desktop.html', False)]

srv, base = (None, BASE) if BASE else T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, page, mob) in DEVS:
        ctx, pg, errs = T.open_page(br, base, page, '#live', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(2200)
        r = pg.evaluate(Q)
        tag = 'live_%dx%d_%s' % (w, h, 'local' if not BASE else 'remote')
        pg.screenshot(path='/workspace/screenshots/v3158/' + tag + '.png')
        print('%4dx%-4d %-12s zoom y=%4d b=%4d w=%3d off=%s hit=%s errs=%d' % (
            w, h, page, r['zoom']['y'], r['zoom']['b'], r['zoom']['w'],
            [(b['id'], b['y']) for b in r['off']], r['hit'], len(errs)))
        ctx.close()
    br.close()
if srv:
    srv.shutdown()

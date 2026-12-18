import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, base = T.local_server()
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390,844), mobile=True)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch(e){}")
        for v in ['today','catalog','sites','learn','news','board','plan','live','manual','mypage','lab','skymap']:
            pg.evaluate("location.hash='#%s'" % v)
            pg.wait_for_timeout(500)
            info = pg.evaluate("""()=>{const h=document.getElementById('siteHeader');const hb=h.getBoundingClientRect();const sb=document.querySelector('.hub-tabs');return {scrollY:Math.round(scrollY), head:{y:Math.round(hb.y),h:Math.round(hb.height)}, tabs: sb?{y:Math.round(sb.getBoundingClientRect().y),h:Math.round(sb.getBoundingClientRect().height)}:null, docH:Math.round(document.documentElement.scrollHeight)}}""")
            print(v, json.dumps(info))
        pg.wait_for_timeout(400)
        print('splash:', pg.evaluate("()=>{const s=document.getElementById('bwSplash'); if(!s) return null; const cs=getComputedStyle(s); return {op:cs.opacity,disp:cs.display,cls:s.className}}"))
        ctx.close(); br.close()
finally:
    srv.shutdown()

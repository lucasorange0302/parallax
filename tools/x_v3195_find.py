import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
QS = ['달력','구름','퀴즈','명소','로그','공유','피드백','출처','설치','레드','용어','위성','촬영','도감','별자리','일식','유성우','명왕성','사진','백업','지도','알림','폰트','글자','고도','달','행성','시간','날씨','메모']
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    for q in QS:
        res = pg.evaluate("""(q) => { const i = document.getElementById('siteFind'); i.value = q; i.dispatchEvent(new Event('input', {bubbles:true}));
            const out = window.SkyFind ? (window.SkyFind.search ? window.SkyFind.search(q) : null) : null;
            const rows = [...document.querySelectorAll('#siteFindResults a, .sf-item, .sf-row, #siteFindList > *')].slice(0,4).map(e => e.innerText.replace(/\\n/g,' | ').slice(0,60));
            return JSON.stringify({q, n: out ? out.length : null, rows}); }""", q)
        print(res)
    ctx.close(); br.close(); srv.shutdown()

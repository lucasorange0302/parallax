import json, sys
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#glossary', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    print('glossary', pg.evaluate("()=>({sub: document.querySelector('#glossary .section-sub').innerText.slice(0,80), rows: document.querySelectorAll('#glossaryList > *, #glossaryPanel .gl-item, .gl-card').length, D: window.D ? (D.glossary||[]).length : null})"))
    pg.evaluate("()=>{ location.hash='#records'; }"); pg.wait_for_timeout(700)
    print('records', pg.evaluate("()=>({cards: document.querySelectorAll('#recList .rec-card').length, note: [...document.querySelectorAll('#records .panel-note,#records .section-sub')].map(e=>e.innerText).slice(0,4)})"))
    pg.evaluate("()=>{ location.hash='#sites'; }"); pg.wait_for_timeout(1000)
    print('sites', pg.evaluate("()=>({count: document.getElementById('siteCount') ? document.getElementById('siteCount').innerText : '', cards: document.querySelectorAll('#siteGrid .site-card').length})"))
    pg.evaluate("()=>{ location.hash='#catalog'; }"); pg.wait_for_timeout(900)
    print('catalog', pg.evaluate("()=>({total: document.getElementById('catTotal') ? document.getElementById('catTotal').innerText : document.body.innerText.match(/전체 [\\d,]+종/)?.[0] })"))
    pg.evaluate("()=>{ location.hash='#notices'; }"); pg.wait_for_timeout(800)
    print('notices', pg.evaluate("()=>({count: (document.body.innerText.match(/\\d+개의 업데이트/)||[])[0]})"))
    pg.evaluate("()=>{ location.hash='#spacearchive'; }"); pg.wait_for_timeout(1200)
    print('archive', pg.evaluate("()=>({note: [...document.querySelectorAll('#spacearchive .panel-note, #spacearchive .section-sub')].map(e=>e.innerText.slice(0,80)).slice(0,3)})"))
    ctx.close(); br.close()

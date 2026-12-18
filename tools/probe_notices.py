import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3129')
OUT.mkdir(parents=True, exist_ok=True)
srv, BASE = T.local_server()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w,h,path,mob,tag) in [(390,844,'mobile.html',True,'p390'),(1280,800,'desktop.html',False,'d1280')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#notices', viewport=(w,h), mobile=mob)
        pg.wait_for_timeout(2500)
        pg.evaluate("""() => { ['bwSplash','bwWelcome'].forEach(id => { const e = document.getElementById(id); if (e && e.parentNode) e.parentNode.removeChild(e); }); const ck = document.querySelector('.cookie-float, #cookieFloat'); if (ck) ck.style.display = 'none'; }""")
        pg.wait_for_timeout(500)
        st = pg.evaluate("""() => ({ stats: document.getElementById('ntStats').textContent,
          cards: document.querySelectorAll('#ntList .nt-card').length,
          first: (document.querySelector('#ntList .nt-card')||{}).textContent || '',
          ov: document.documentElement.scrollWidth - document.documentElement.clientWidth })""")
        print(tag, json.dumps(st, ensure_ascii=False)[:400], 'errs', errs[:3])
        pg.screenshot(path=str(OUT/('%s-notices.png' % tag)))
        # 펼치기
        pg.evaluate("() => { const c = document.querySelectorAll('#ntList .nt-card')[1]; if (c) c.click(); }")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT/('%s-notices-open.png' % tag)))
        # 검색
        pg.fill('#ntQuery', '관측 명소')
        pg.wait_for_timeout(600)
        print(tag, 'search', pg.evaluate("() => [document.getElementById('ntStats').textContent, document.querySelectorAll('#ntList .nt-card').length]"))
        pg.screenshot(path=str(OUT/('%s-notices-search.png' % tag)))
        # 필터
        pg.fill('#ntQuery', '')
        pg.wait_for_timeout(400)
        pg.evaluate("() => document.querySelector('[data-nt=\"v100\"]').click()")
        pg.wait_for_timeout(500)
        print(tag, 'v100', pg.evaluate("() => [document.getElementById('ntStats').textContent, document.querySelectorAll('#ntList .nt-card').length]"))
        ctx.close()
    br.close()
srv.shutdown(); print('done')

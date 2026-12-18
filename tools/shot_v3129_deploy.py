import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/workspace/screenshots/v3129')
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, h, path, mob, tag) in [(390, 844, 'mobile.html', True, 'deploy-p390'), (1280, 800, 'desktop.html', False, 'deploy-d1280')]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#notices', viewport=(w, h), mobile=mob)
        pg.evaluate("""() => { try { localStorage.setItem('ob.site', JSON.stringify({name:'서울특별시 중구', lat:37.5665, lon:126.978, bortle:8})); } catch (e) {} }""")
        pg.reload(wait_until='networkidle')
        pg.wait_for_timeout(3000)
        pg.evaluate("""() => { ['bwSplash','bwWelcome'].forEach(id => { const e = document.getElementById(id); if (e && e.parentNode) e.parentNode.removeChild(e); }); const ck = document.querySelector('.cookie-float, #cookieFloat'); if (ck) ck.style.display = 'none'; }""")
        pg.wait_for_timeout(600)
        pg.screenshot(path=str(OUT / ('%s-notices.png' % tag)))
        pg.evaluate("() => document.querySelectorAll('#ntList .nt-card')[1].click()")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(OUT / ('%s-notices-open.png' % tag)))
        # 라이브 「지금 볼 수 있는 것」
        pg.evaluate("() => { location.hash = '#live'; }")
        pg.wait_for_timeout(2500)
        if mob:
            pg.click('#liveToolsBtn'); pg.wait_for_timeout(700)
        pg.evaluate("""() => { const ck = document.querySelector('.cookie-float, #cookieFloat'); if (ck) ck.style.display = 'none'; }""")
        pg.screenshot(path=str(OUT / ('%s-live-best.png' % tag)))
        print(tag, 'errs', errs[:3])
        ctx.close()
    br.close()
print('done')

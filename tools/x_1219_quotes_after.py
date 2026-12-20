import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(600)
        txt = pg.evaluate("() => [...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden).map(x=>x.innerText).join('\\n')")
        if st in ('today','catalog','calendar','sites','guide','science','records'):
            import re
            hits = re.findall(r'「[^」\n]{1,40}」', txt)
            print(st, len(hits), hits[:8])
        if st=='guide': print('  has title', '「반짝이지 않는 점」을 찾으세요' in txt)
        if st=='science': print('  has science', '「시상 좋은 밤」' in txt)
        if st=='calendar': print('  has 04:50', '새벽 04:50 월출' in txt, '06:13', '천문박명 06:13' in txt, '4:50' in txt)
    # catalog detail M42
    pg.evaluate("location.hash='#catalog'"); pg.wait_for_timeout(700)
    pass
    mt = None
    print('modal quote:', mt)
    ctx.close(); br.close(); srv.shutdown()

import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
OUT=pathlib.Path('/workspace/screenshots/v3191')
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#calendar',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("document.getElementById('eventList').scrollIntoView({block:'start'}); window.scrollBy(0,-150)")
    pg.wait_for_timeout(500)
    pg.screenshot(path=str(OUT/'before_event_list_390.png'))
    pg.evaluate("document.querySelectorAll('.event-item')[2].scrollIntoView({block:'center'})")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT/'before_event_list2_390.png'))
    # 2027-02-07 item
    pg.evaluate("""() => { const it=[...document.querySelectorAll('#eventList .event-item')].find(e=>e.innerText.includes('금환일식')); if(it) it.scrollIntoView({block:'center'}); }""")
    pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT/'before_event_invis_390.png'))
    ctx.close(); br.close()

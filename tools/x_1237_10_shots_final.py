#!/usr/bin/env python3
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
PREFIX = sys.argv[1] if len(sys.argv)>1 else 'vercel'
BASE = sys.argv[2] if len(sys.argv)>2 else 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/screenshots/v3237'); OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1 records
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#records', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const e=document.querySelector('#records figcaption'); if(e) e.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT/(PREFIX+'_records_ton618_390.png')))
    ctx.close()
    # 2 sites gapyeong
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#sites', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("""()=>{ const c=[...document.querySelectorAll('#sites .site-card, .site-card')].find(x=>x.innerText.includes('가평 연인산')); if(c) c.scrollIntoView({block:'center'}); }""")
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT/(PREFIX+'_sites_gapyeong_390.png')))
    ctx.close()
    # 3 calendar event (12/24 보름달 26차 문구)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#calendar', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1900)
    pg.evaluate("""()=>{ const items=[...document.querySelectorAll('#eventList .event-item')]; const it=items.find(x=>x.innerText.includes('가장 큰 보름달')) || items[0]; if(it) it.scrollIntoView({block:'center'}); }""")
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT/(PREFIX+'_calendar_event_390.png')))
    ctx.close()
    # 4 live switches
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b && b.getAttribute('aria-expanded')!=='true') b.click(); }")
    pg.wait_for_timeout(700)
    pg.evaluate("()=>{ const c=document.getElementById('liveCompAuto'); if(c) c.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(OUT/(PREFIX+'_live_switches_390.png')))
    ctx.close()
    br.close()
print('shots ok', PREFIX, BASE)

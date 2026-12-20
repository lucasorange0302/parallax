#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
out={}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # menu reopen scroll + chip heights at 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.click('#tabMore'); pg.wait_for_timeout(420)
    pg.evaluate("()=>{const m=document.getElementById('moreMenu'); m.scrollTop=500;}"); pg.wait_for_timeout(120)
    out['scroll_set'] = pg.evaluate("()=>document.getElementById('moreMenu').scrollTop")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(320)
    pg.click('#tabMore'); pg.wait_for_timeout(420)
    out['reopen_scroll_390'] = pg.evaluate("()=>document.getElementById('moreMenu').scrollTop")
    out['chips'] = json.loads(pg.evaluate("""()=>{ const c=[...document.querySelectorAll('#moreMenu .mv-chip')].map(e=>{const r=e.getBoundingClientRect(); return {t:e.innerText.trim().replace(/\\s+/g,' ').slice(0,12), h:Math.round(r.height)};});
      const vn=document.querySelector('#moreMenu .ver-now'); const cs=vn?getComputedStyle(vn):null;
      return JSON.stringify({chips:c, verNow: cs?Math.round(parseFloat(cs.fontSize)*100)/100:null}); }"""))
    out['cc_hint'] = pg.evaluate("()=>{ const e=document.querySelector('.cc-hint'); return e?e.innerText:''; }")
    out['menu_texts'] = pg.evaluate("()=>{ const d=document.getElementById('deepMenuNote'); const c=document.querySelector('#cookieFloatToggle small'); return {deep: d?d.textContent:'', cookie: c?c.textContent:''}; }")
    ctx.close()
    # manual tip + site warn
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#manual', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    out['manual_tip'] = pg.evaluate("()=>{ const e=[...document.querySelectorAll('.mn-find-tip')].map(x=>x.innerText.trim()); return e; }")
    ctx.close()
    # desktop 1280 reopen scroll
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280,800), mobile=False)
    pg.wait_for_timeout(1500)
    pg.click('#btnMore'); pg.wait_for_timeout(420)
    pg.evaluate("()=>{const m=document.getElementById('moreMenu'); m.scrollTop=500;}"); pg.wait_for_timeout(120)
    out['scroll_set_1280'] = pg.evaluate("()=>document.getElementById('moreMenu').scrollTop")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(320)
    pg.click('#btnMore'); pg.wait_for_timeout(420)
    out['reopen_scroll_1280'] = pg.evaluate("()=>document.getElementById('moreMenu').scrollTop")
    ctx.close()
    # calendar before: 390 tab stops / keys
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#calendar', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1800)
    out['cal_before'] = json.loads(pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#skcGrid button.skc-day')]; return JSON.stringify({days:b.length, tabbable:b.filter(x=>x.tabIndex>=0).length}); }"""))
    pg.evaluate("()=>{ document.querySelector('#skcGrid button.skc-day').focus(); }")
    a0 = pg.evaluate("()=>document.activeElement.getAttribute('aria-label').slice(0,14)")
    moved = 0
    for k in ['ArrowRight','ArrowDown','ArrowLeft','Home','End','PageDown']:
        pg.keyboard.press(k); pg.wait_for_timeout(70)
        if pg.evaluate("()=>document.activeElement.getAttribute('aria-label')")[:14] != a0: moved += 1
    out['cal_before']['keys_moved'] = moved
    # tab from first day: how many Tabs until outside grid
    pg.evaluate("()=>{ document.querySelector('#skcGrid button.skc-day').focus(); }")
    n = 0
    for i in range(60):
        pg.keyboard.press('Tab'); pg.wait_for_timeout(15); n += 1
        if not pg.evaluate("()=>!!document.activeElement.closest('#skcGrid')"): break
    out['cal_before']['tabs_to_leave'] = n
    ctx.close()
    # hub tabs home/end before
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#learn', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.evaluate("()=>document.querySelector('#hubTab-learn').focus()")
    hs=[]
    for k in ['End','Home','ArrowRight','ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(80); hs.append([k, pg.evaluate("()=>document.activeElement.id")])
    out['hub_tabs_before']=hs
    ctx.close()
    # text lengths of menu rows & manual tip before (for char count)
    br.close()
pathlib.Path('/workspace/tmp/v3207/before2.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(out, ensure_ascii=False, indent=1)[:3000])

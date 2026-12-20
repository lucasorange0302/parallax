import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    # hub tab switching: scroll position behavior
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#learn',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>window.scrollTo(0, 1400)"); pg.wait_for_timeout(300)
    y0=pg.evaluate("()=>Math.round(scrollY)")
    pg.evaluate("()=>{ const t=document.getElementById('hubTab-guide'); t.click(); }"); pg.wait_for_timeout(900)
    y1=pg.evaluate("()=>Math.round(scrollY)")
    st=pg.evaluate("()=>({hash:location.hash, screen:document.body.dataset.screen, active:document.activeElement.id||document.activeElement.tagName, head:(document.querySelector('#guide .section-head h2')||{}).innerText||''})")
    print('HUB SCROLL jump:', y0, '->', y1, st)
    # via Enter key on hub tab
    pg.evaluate("()=>{ document.getElementById('hubTab-guide').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
    print('HUB ENTER:', pg.evaluate("()=>({hash:location.hash, y:Math.round(scrollY), active:document.activeElement.id||document.activeElement.tagName})"))
    ctx.close()

    # history-views after opening history learn tab
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#learn',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ document.querySelector('.learn-tab[data-learn-tab=\"history\"]').click(); }"); pg.wait_for_timeout(700)
    hv=json.loads(pg.evaluate("""()=>{ const tl=document.querySelector('.history-views'); if(!tl) return JSON.stringify(null);
      const tabs=[...tl.querySelectorAll('[role=tab]')];
      return JSON.stringify({n:tabs.length, tabidx:tabs.map(t=>t.tabIndex), sel:tabs.map(t=>t.getAttribute('aria-selected')), ids:tabs.map(t=>t.getAttribute('data-hview'))}); }"""))
    print('HISTORY VIEWS:', hv)
    if hv:
        pg.evaluate("()=>{ const t=document.querySelector('.history-views [data-hview=\"era\"]'); t.focus(); }")
        seq=[]
        for k in ['ArrowRight','ArrowLeft','End','Home']:
            pg.keyboard.press(k); pg.wait_for_timeout(80)
            seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.getAttribute('data-hview')||'')+'|'+(a.getAttribute('aria-selected')||'');}")])
        print('HISTORY KEYS:', seq)
    ctx.close()

    # 390 catalog cat-tabs End/Home + focus ring
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#catalog',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ document.getElementById('tabObjects').focus(); }")
    pg.keyboard.press('End'); pg.wait_for_timeout(120)
    print('CAT END:', pg.evaluate("()=>document.activeElement.id"))
    ctx.close()

    # tab focus-visible outline check on learn-tab/lab-tab/tier-tab through keyboard
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#learn',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ location.hash='#today'; }"); pg.wait_for_timeout(700)
    pg.evaluate("()=>{ document.querySelector('#tierTabs .tier-tab').focus(); }")
    pg.keyboard.press('Tab'); pg.keyboard.press('Shift+Tab'); pg.wait_for_timeout(100)
    print('TIER outline:', pg.evaluate("()=>{const cs=getComputedStyle(document.activeElement); return cs.outlineStyle+' '+cs.outlineWidth+' '+cs.outlineColor+' '+document.activeElement.className;}"))
    ctx.close()
    br.close()

import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
srv, BASE = T.local_server()
out={}
with sync_playwright() as p:
    br=p.chromium.launch(args=['--no-sandbox'])
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#today',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    # sitefind aria
    pg.evaluate("()=>{ document.querySelector('#tabMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    print('SF0', pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList'); return {role:i.getAttribute('role'),exp:i.getAttribute('aria-expanded'),ctrl:i.getAttribute('aria-controls'),auto:i.getAttribute('aria-autocomplete'),actd:i.getAttribute('aria-activedescendant'),listRole:l.getAttribute('role'),listLabel:l.getAttribute('aria-label')};}"""))
    pg.fill('#siteFind','달력'); pg.wait_for_timeout(320)
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(120)
    print('SF1', pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList'),it=l.querySelector('.mf-item'); return {exp:i.getAttribute('aria-expanded'),actd:i.getAttribute('aria-activedescendant'),itemRole:it.getAttribute('role'),itemId:it.id,itemSel:it.getAttribute('aria-selected'),act:it.classList.contains('is-act'),n:l.querySelectorAll('.mf-item').length};}"""))
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(100)
    print('SF2', pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList'); 
      const sel=[...l.querySelectorAll('.mf-item')].map(x=>x.getAttribute('aria-selected'));
      return {actd:i.getAttribute('aria-activedescendant'),sel:sel};}"""))
    pg.fill('#siteFind','zzzz'); pg.wait_for_timeout(300)
    print('SF3 nokey', pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList'); return {exp:i.getAttribute('aria-expanded'),actd:i.getAttribute('aria-activedescendant'),hidden:l.hidden};}"""))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(250)
    print('SF4 after esc', pg.evaluate("""()=>{const i=document.getElementById('siteFind'),l=document.getElementById('siteFindList'); return {exp:i.getAttribute('aria-expanded'),actd:i.getAttribute('aria-activedescendant'),hidden:l.hidden,menuHidden:document.getElementById('moreMenu').hidden};}"""))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(250)
    # tab roving on today
    print('TIER0', pg.evaluate("()=>[...document.querySelectorAll('#tierTabs .tier-tab')].map(t=>t.tabIndex)"))
    pg.evaluate("()=>{document.querySelector('#tierTabs .tier-tab[tabindex=\"0\"]').focus();}")
    seq=[]
    for k in ['ArrowRight','ArrowRight','End','Home','ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(150)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.innerText||'').trim()+'|'+(a.getAttribute('aria-selected')||'')+'|'+a.tabIndex+'|'+(a.getAttribute('data-tier')||'')+'|eq:'+OneulBam.state.equip;}")])
    print('TIER KEYS', seq)
    ctx.close()
    # catalog home/end
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#catalog',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>document.getElementById('tabObjects').focus()")
    seq=[]
    for k in ['ArrowRight','End','Home']:
        pg.keyboard.press(k); pg.wait_for_timeout(120)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return a.id+'|'+a.getAttribute('aria-selected')+'|'+a.tabIndex;}")])
    print('CAT', seq)
    ctx.close()
    # learn tabs
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#learn',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    print('LT0', pg.evaluate("()=>[...document.querySelectorAll('.learn-tab')].map(t=>t.tabIndex)"))
    pg.evaluate("()=>document.querySelector('.learn-tab.is-active').focus()")
    seq=[]
    for k in ['ArrowRight','ArrowRight','ArrowRight','Home','End','ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(250)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.getAttribute('data-learn-tab')||'')+'|'+a.getAttribute('aria-selected')+'|'+a.tabIndex+'|cur:'+!document.getElementById('learnCurriculum').hidden+'|his:'+!document.getElementById('learnHistory').hidden;}")])
    print('LT KEYS', seq)
    # learn levels
    pg.evaluate("()=>{document.querySelector('.learn-tab[data-learn-tab=\"curriculum\"]').click();}"); pg.wait_for_timeout(300)
    print('LL0', pg.evaluate("()=>[...document.querySelectorAll('.learn-level')].map(t=>t.tabIndex)"))
    pg.evaluate("()=>document.querySelector('.learn-level.is-active').focus()")
    seq=[]
    for k in ['ArrowRight','End','Home','ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(200)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.innerText||'').trim()+'|'+a.getAttribute('aria-selected')+'|'+a.tabIndex;}")])
    print('LL KEYS', seq)
    # history views
    pg.evaluate("()=>document.querySelector('.learn-tab[data-learn-tab=\"history\"]').click();"); pg.wait_for_timeout(500)
    print('HV0', pg.evaluate("()=>[...document.querySelectorAll('.history-views [data-hview]')].map(t=>t.tabIndex)"))
    pg.evaluate("()=>document.querySelector('[data-hview=\"era\"]').focus()")
    seq=[]
    for k in ['ArrowRight','ArrowLeft','End','Home']:
        pg.keyboard.press(k); pg.wait_for_timeout(200)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.getAttribute('data-hview')||'')+'|'+a.getAttribute('aria-selected')+'|'+a.tabIndex+'|who:'+document.querySelector('#learnHistory').classList.contains('is-who');}")])
    print('HV KEYS', seq)
    print('learn errs', errs[:3])
    ctx.close()
    # lab tabs
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#lab',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1400)
    print('LAB0', pg.evaluate("()=>[...document.querySelectorAll('.lab-tab')].map(t=>t.tabIndex)"))
    pg.evaluate("()=>document.querySelector('.lab-tab.is-active').focus()")
    seq=[]
    for k in ['ArrowRight','End','Home','ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(150)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.getAttribute('data-tab')||'')+'|'+a.getAttribute('aria-selected')+'|'+a.tabIndex;}")])
    print('LAB KEYS', seq)
    print('LAB anim', pg.evaluate("()=>{const p=document.querySelector('.lab-panel.is-active'); const cs=getComputedStyle(p); return cs.animationName+'|'+cs.animationDuration;}"),
          pg.evaluate("()=>{const t=document.querySelector('.lab-tab'); const cs=getComputedStyle(t); return cs.transitionProperty+'|'+cs.transitionDuration;}"))
    ctx.close()
    # mypage tabs
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#mypage',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    print('MP0', pg.evaluate("()=>[...document.querySelectorAll('#mpTabs [data-mp-tab]')].map(t=>t.tabIndex)"))
    pg.evaluate("()=>document.querySelector('#mpTabs .is-active').focus()")
    seq=[]
    for k in ['ArrowRight','End','Home','ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(200)
        seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.getAttribute('data-mp-tab')||'')+'|'+a.getAttribute('aria-selected')+'|'+a.tabIndex;}")])
    print('MP KEYS', seq)
    ctx.close()
    # learn panel anim
    ctx,pg,errs=T.open_page(br,BASE,'mobile.html','#learn',viewport=(390,844),mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>document.querySelector('.learn-tab[data-learn-tab=\"qna\"]').click()"); pg.wait_for_timeout(100)
    print('LEARN anim', pg.evaluate("()=>{const p=document.getElementById('learnQna'); const cs=getComputedStyle(p); return cs.animationName+'|'+cs.animationDuration;}"))
    ctx.close()
    br.close()
srv.shutdown()

#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
out = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    for st in STATES:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st)
        pg.wait_for_timeout(900 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1300)
        info = json.loads(pg.evaluate(r"""()=>{
          const vis = [...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0] || document.body;
          const out = [];
          vis.querySelectorAll('[role=tablist], .skc-tabs, .cat-tabs, .learn-tabs, .tier-tabs, .hview, .history-views, .learn-levels').forEach(tl=>{
            const tabs = [...tl.querySelectorAll('[role=tab]')].filter(e=>e.getClientRects().length);
            out.push({cls:(tl.className||'').toString().slice(0,30), id:tl.id, n:tabs.length,
              tabidx: tabs.map(t=>t.tabIndex), sel: tabs.map(t=>t.getAttribute('aria-selected')),
              ctrl: tabs.map(t=>(t.getAttribute('aria-controls')||'')).filter(Boolean).length,
              ids: tabs.map(t=>t.id||t.dataset?Object.values(t.dataset||{})[0]||'':'' )});
          });
          return JSON.stringify(out);
        }"""))
        if info: out[st] = info
    print(json.dumps(out, ensure_ascii=False, indent=1))

    # keyboard test on each widget found
    tests = [
      ('catalog', '.cat-tabs', '#tabObjects'),
      ('today', '#tierTabs', None),
      ('learn', '.learn-tabs', '[data-learn-tab="curriculum"]'),
      ('learn', '.learn-levels', None),
      ('learn', '.history-views', '[data-hview="era"]'),
    ]
    for st, sel, first in tests:
        pg.evaluate("(s)=>{location.hash='#'+s;}", st)
        pg.wait_for_timeout(1000)
        r = json.loads(pg.evaluate("""(sel)=>{ const tl=document.querySelector(sel); if(!tl) return JSON.stringify(null);
          const tabs=[...tl.querySelectorAll('[role=tab]')].filter(e=>e.getClientRects().length);
          if(!tabs.length) return JSON.stringify({n:0});
          const t0=tabs.find(t=>t.tabIndex===0)||tabs[0]; t0.focus();
          return JSON.stringify({n:tabs.length, id0:t0.id||t0.innerText.trim().slice(0,10), tabidx:tabs.map(t=>t.tabIndex)}); }""", sel))
        if not r or not r.get('n'):
            print('SKIP', st, sel, r); continue
        seq=[]
        for k in ['ArrowRight','ArrowRight','ArrowLeft','End','Home']:
            pg.keyboard.press(k); pg.wait_for_timeout(80)
            seq.append([k, pg.evaluate("()=>{const a=document.activeElement; return (a.id||'')+'|'+(a.innerText||'').trim().replace(/\\s+/g,' ').slice(0,12)+'|'+(a.getAttribute('aria-selected')||'');}")])
        print('TAB', st, sel, json.dumps(r, ensure_ascii=False), json.dumps(seq, ensure_ascii=False))
        pg.keyboard.press('Escape')
    ctx.close()

    # ARIA snapshot of sitefind
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ document.querySelector('#tabMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    sf = json.loads(pg.evaluate("""()=>{ const i=document.getElementById('siteFind'), l=document.getElementById('siteFindList');
      const at=i?i.getAttribute('role'):null; return JSON.stringify({role:i.getAttribute('role'), exp:i.getAttribute('aria-expanded'), ctrl:i.getAttribute('aria-controls'), auto:i.getAttribute('aria-autocomplete'), actd:i.getAttribute('aria-activedescendant'), listRole:l.getAttribute('role'), listHidden:l.hidden, listLabel:l.getAttribute('aria-label')}); }"""))
    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(320)
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(120)
    sf2 = json.loads(pg.evaluate("""()=>{ const i=document.getElementById('siteFind'), l=document.getElementById('siteFindList');
      const it=l.querySelector('.mf-item'); return JSON.stringify({exp:i.getAttribute('aria-expanded'), actd:i.getAttribute('aria-activedescendant'), listRole:l.getAttribute('role'), listHidden:l.hidden, n:l.querySelectorAll('.mf-item').length, itemRole:it?it.getAttribute('role'):null, itemId:it?it.id:null, itemSel:it?it.getAttribute('aria-selected'):null, itemAct:it?it.classList.contains('is-act'):null, note:document.getElementById('siteFindNote').textContent}); }"""))
    print('SITEFIND', json.dumps(sf, ensure_ascii=False))
    print('SITEFIND_AFTER_DOWN', json.dumps(sf2, ensure_ascii=False))
    ctx.close()
    br.close()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/tmp/v3209'); OUT.mkdir(parents=True, exist_ok=True)
res = {}

def run(br, base, tag):
    out = {}
    # ---------- auth 390
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('[data-au-in]')].filter(e=>e.getClientRects().length)[0]; b.click(); }")
    pg.wait_for_timeout(500)
    out['auth0'] = json.loads(pg.evaluate("""()=>{
      const d=document.getElementById('authModal');
      const tabs=[...d.querySelectorAll('.au-tab')];
      const panel=d.querySelector('#auForm');
      const boxes=tabs.map(t=>{const r=t.getBoundingClientRect(); return Math.round(r.height);});
      return JSON.stringify({open:!d.hidden, n:tabs.length,
        tabIdx:tabs.map(t=>t.tabIndex), sel:tabs.map(t=>t.getAttribute('aria-selected')),
        ctrl:tabs.map(t=>t.getAttribute('aria-controls')), ids:tabs.map(t=>t.id),
        panelRole:panel?panel.getAttribute('role'):null, panelLab:panel?panel.getAttribute('aria-labelledby'):null,
        panels:d.querySelectorAll('[role=tabpanel]').length, focus:document.activeElement.id,
        tabH:boxes, dialogRole:d.querySelector('[role=dialog]')?d.querySelector('[role=dialog]').getAttribute('aria-modal'):null});
    }"""))
    pg.evaluate("()=>{ document.querySelector('.au-tab').focus(); }")
    seq = []
    for k in ['ArrowRight','ArrowRight','ArrowLeft','End','Home']:
        pg.keyboard.press(k); pg.wait_for_timeout(150)
        seq.append(pg.evaluate("""()=>{const a=document.activeElement; const p=document.getElementById('auForm');
          return [a.id, a.getAttribute('data-au-tab'), a.getAttribute('aria-selected'), a.tabIndex,
            (document.getElementById('auTitle')||{}).textContent||'', document.querySelector('.au-nick-field').hidden,
            p?p.getAttribute('aria-labelledby'):null, document.getElementById('auSubmit').textContent];}"""))
    out['auth_keys'] = seq
    # tab stops within modal: from first tab Tab → email (not second tab)
    pg.evaluate("()=>{ document.querySelector('.au-tab').focus(); }")
    pg.keyboard.press('Tab'); pg.wait_for_timeout(120)
    out['auth_tab1'] = pg.evaluate("()=>{const a=document.activeElement; return [a.id, a.className.slice(0,20)];}")
    pg.evaluate("()=>{ document.querySelector('[data-au-tab=\"signup\"]').click(); }"); pg.wait_for_timeout(200)
    out['auth_click'] = json.loads(pg.evaluate("""()=>{const tabs=[...document.querySelectorAll('.au-tab')];
      return JSON.stringify({idx:tabs.map(t=>t.tabIndex), sel:tabs.map(t=>t.getAttribute('aria-selected')),
        nick:document.querySelector('.au-nick-field').hidden, lab:document.getElementById('auForm').getAttribute('aria-labelledby'),
        title:document.getElementById('auTitle').textContent});}"""))
    # focus ring on keyboard-selected tab
    out['auth_outline'] = pg.evaluate("()=>{const b=document.querySelector('.au-tab[aria-selected=\"true\"]'); b.focus(); const cs=getComputedStyle(b); return cs.outlineStyle+' '+cs.outlineWidth;}")
    out['auth_errs'] = errs[:3]
    ctx.close()

    # ---------- gallery 390
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ document.querySelector('.obj-card').click(); }")
    pg.wait_for_timeout(1000)
    for _ in range(18):
        n = pg.evaluate("()=>{ const f=document.querySelector('#modalBody .sg'); return f? +(f.getAttribute('data-loaded')||0): 0; }")
        if n and n >= 3: break
        pg.wait_for_timeout(450)
    pg.wait_for_timeout(400)
    out['gal0'] = json.loads(pg.evaluate("""()=>{
      const f=document.querySelector('#modalBody .sg'); if(!f) return JSON.stringify(null);
      const th=[...f.querySelectorAll('.sg-thumb')];
      const shot=f.querySelector('.sg-shot');
      const boxes=th.map(t=>{const r=t.getBoundingClientRect(); return [Math.round(r.width),Math.round(r.height)];});
      return JSON.stringify({loaded:f.getAttribute('data-loaded'), n:th.length,
        tabIdx:th.map(t=>t.tabIndex), sel:th.map(t=>t.getAttribute('aria-selected')),
        ids:th.map(t=>t.id), ctrl:th.map(t=>t.getAttribute('aria-controls')),
        shotId:shot.id, shotRole:shot.getAttribute('role'), shotLabel:shot.getAttribute('aria-label'),
        listRole:f.querySelector('.sg-thumbs').getAttribute('role'), panelCount:f.querySelectorAll('[role=tabpanel]').length,
        thumbBox:boxes, arrow:(()=>{const a=f.querySelector('.sg-prev'); if(!a) return null; const r=a.getBoundingClientRect(); return [Math.round(r.width),Math.round(r.height)];})()});
    }"""))
    # focus first thumb, arrow keys
    pg.evaluate("()=>{ document.querySelector('#modalBody .sg-thumb').focus(); }")
    kseq = []
    for k in ['ArrowRight','ArrowRight','End','Home','ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(180)
        kseq.append(pg.evaluate("""()=>{const a=document.activeElement; const f=document.querySelector('#modalBody .sg');
          const th=[...f.querySelectorAll('.sg-thumb')]; const an=f.querySelector('.sg-img').getAnimations();
          return [a.className.slice(0,22), a.getAttribute('data-i'), a.getAttribute('aria-selected'), a.tabIndex,
            f.querySelector('.sg-count').textContent, th.filter(t=>t.tabIndex===0).length,
            !!(a.closest && a.closest('.sg-thumbs')), an.length?an[0].playState+':'+Math.round(an[0].currentTime||0):'none',
            an.length?an[0].animationName:'none']; }"""))
    out['gal_keys'] = kseq
    # Enter on active thumb -> focus stays on thumb, count changes
    pg.evaluate("()=>{ const t=document.querySelector('#modalBody .sg-thumb[data-i=\"1\"]'); if(t) t.focus(); }")
    pg.wait_for_timeout(120)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(350)
    out['gal_after_enter'] = json.loads(pg.evaluate("""()=>{const a=document.activeElement; const f=document.querySelector('#modalBody .sg');
      const th=[...f.querySelectorAll('.sg-thumb')];
      return JSON.stringify({activeTag:a.tagName, activeCls:(a.className||'').toString().slice(0,24), activeData:a.getAttribute('data-i'),
        activeInDialog:!!a.closest('#modalBody'), activeIdx:th.indexOf(a), idx:th.findIndex(t=>t.classList.contains('is-active')),
        sel:th.map(t=>t.getAttribute('aria-selected')), tabIdx:th.map(t=>t.tabIndex), count:f.querySelector('.sg-count').textContent,
        shotLabel:f.querySelector('.sg-shot').getAttribute('aria-label')});}"""))
    # shot arrow key still works, focus stays on shot
    pg.evaluate("()=>{ document.querySelector('#modalBody .sg-shot').focus(); }")
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(300)
    out['gal_shot_key'] = pg.evaluate("""()=>{const a=document.activeElement; const f=document.querySelector('#modalBody .sg');
      return [a.className.slice(0,20), f.querySelector('.sg-count').textContent];}""")
    # modal 1280 thumbs
    out['gal_errs'] = errs[:3]
    ctx.close()

    # reduced motion: sg-img animation none
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.emulate_media(reduced_motion='reduce')
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ document.querySelector('.obj-card').click(); }")
    pg.wait_for_timeout(1000)
    for _ in range(14):
        n = pg.evaluate("()=>{ const f=document.querySelector('#modalBody .sg'); return f? +(f.getAttribute('data-loaded')||0): 0; }")
        if n and n >= 2: break
        pg.wait_for_timeout(450)
    out['gal_rm'] = pg.evaluate("()=>{const im=document.querySelector('#modalBody .sg-img'); const cs=getComputedStyle(im); return cs.animationName+'|'+cs.animationDuration;}")
    ctx.close()
    res[tag] = out

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()
    run(br, base, 'local')
    srv.shutdown()
    br.close()
(OUT / 'probe_after.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(res, ensure_ascii=False, indent=1))

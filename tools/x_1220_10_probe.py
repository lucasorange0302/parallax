#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/tmp/v3209'); OUT.mkdir(parents=True, exist_ok=True)
res = {}

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # ---------- auth modal 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('[data-au-in]')].filter(e=>e.getClientRects().length)[0]; b.click(); }")
    pg.wait_for_timeout(500)
    res['auth0'] = json.loads(pg.evaluate("""()=>{
      const d=document.getElementById('authModal');
      const tabs=[...d.querySelectorAll('.au-tab')];
      const lists=[...d.querySelectorAll('[role=tablist]')];
      return JSON.stringify({open:!d.hidden, n:tabs.length,
        tabIdx:tabs.map(t=>t.tabIndex), sel:tabs.map(t=>t.getAttribute('aria-selected')),
        ctrl:tabs.map(t=>t.getAttribute('aria-controls')||null), ids:tabs.map(t=>t.id||null),
        listRole:lists[0]?lists[0].getAttribute('role'):null, listLabel:lists[0]?lists[0].getAttribute('aria-label'):null,
        panels:[...d.querySelectorAll('[role=tabpanel]')].length, focus:document.activeElement.id,
        dialogRole:(d.querySelector('[role=dialog]')||{}).getAttribute?d.querySelector('[role=dialog]').getAttribute('aria-modal'):null,
        title:(document.getElementById('auTitle')||{}).textContent||''});
    }"""))
    pg.evaluate("()=>{ document.querySelector('.au-tab').focus(); }")
    seq = []
    for k in ['ArrowRight','ArrowLeft','End','Home']:
        pg.keyboard.press(k); pg.wait_for_timeout(140)
        seq.append(pg.evaluate("()=>{const a=document.activeElement; return [a.getAttribute('data-au-tab'), a.getAttribute('aria-selected'), a.tabIndex, (document.getElementById('auTitle')||{}).textContent||'', document.querySelector('.au-nick-field').hidden];}"))
    res['auth_keys'] = seq
    # click signup tab then check tabindex/aria
    pg.evaluate("()=>{ document.querySelector('[data-au-tab=\"signup\"]').click(); }"); pg.wait_for_timeout(200)
    res['auth_after_click'] = json.loads(pg.evaluate("""()=>{const tabs=[...document.querySelectorAll('.au-tab')];
      return JSON.stringify({idx:tabs.map(t=>t.tabIndex), sel:tabs.map(t=>t.getAttribute('aria-selected')), nickHidden:document.querySelector('.au-nick-field').hidden, focus:document.activeElement.className});}"""))
    res['auth_errs'] = errs[:3]
    ctx.close()

    # ---------- gallery modal 390 (catalog first obj card)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.querySelector('.obj-card'); b.click(); }")
    pg.wait_for_timeout(1200)
    # wait for gallery items up to 8s
    for _ in range(16):
        n = pg.evaluate("()=>{ const f=document.querySelector('#modalBody .sg'); return f? +(f.getAttribute('data-loaded')||0): -1; }")
        if n and n >= 2: break
        pg.wait_for_timeout(500)
    res['gal0'] = json.loads(pg.evaluate("""()=>{
      const f=document.querySelector('#modalBody .sg'); if(!f) return JSON.stringify(null);
      const th=[...f.querySelectorAll('.sg-thumb')];
      const shot=f.querySelector('.sg-shot');
      const tl=f.querySelector('.sg-thumbs');
      return JSON.stringify({loaded:f.getAttribute('data-loaded'), n:th.length,
        tabIdx:th.map(t=>t.tabIndex), sel:th.map(t=>t.getAttribute('aria-selected')),
        ids:th.map(t=>t.id||null), ctrl:th.map(t=>t.getAttribute('aria-controls')||null),
        listRole:tl.getAttribute('role'), listLabel:tl.getAttribute('aria-label'),
        tabpanel:f.querySelectorAll('[role=tabpanel]').length,
        shotRole:shot.getAttribute('role'), shotLabel:shot.getAttribute('aria-label'), shotIdx:shot.getAttribute('tabindex'),
        prevLabel:(f.querySelector('.sg-prev')||{}).getAttribute?f.querySelector('.sg-prev').getAttribute('aria-label'):null,
        focus:document.activeElement.id||document.activeElement.tagName});
    }"""))
    # keyboard on tablist
    pg.evaluate("()=>{ document.querySelector('.sg-thumb').focus(); }")
    kseq = []
    for k in ['ArrowRight','End','Home','ArrowLeft']:
        pg.keyboard.press(k); pg.wait_for_timeout(180)
        kseq.append(pg.evaluate("()=>{const a=document.activeElement; const f=document.querySelector('#modalBody .sg'); return [a.className.slice(0,24), a.getAttribute?a.getAttribute('data-i'):null, a.getAttribute?a.getAttribute('aria-selected'):null, a.tabIndex, f.getAttribute('data-loaded'), f.querySelector('.sg-count').textContent];}"))
    res['gal_keys'] = kseq
    # click thumb 1 (via keyboard Enter) → focus after re-render
    pg.evaluate("()=>{ document.querySelector('.sg-thumb').focus(); }")
    pg.wait_for_timeout(100)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(300)
    res['gal_after_enter'] = json.loads(pg.evaluate("""()=>{const a=document.activeElement; const f=document.querySelector('#modalBody .sg');
      const th=[...f.querySelectorAll('.sg-thumb')];
      return JSON.stringify({activeTag:a.tagName, activeCls:(a.className||'').toString().slice(0,30), activeInDialog:!!a.closest('#modalBody'),
        idx:th.findIndex(t=>t.classList.contains('is-active')), sel:th.map(t=>t.getAttribute('aria-selected')), tabIdx:th.map(t=>t.tabIndex),
        count:f.querySelector('.sg-count').textContent});}"""))
    res['gal_errs'] = errs[:3]
    ctx.close()
    br.close()

(OUT / 'probe_before.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(res, ensure_ascii=False, indent=1))

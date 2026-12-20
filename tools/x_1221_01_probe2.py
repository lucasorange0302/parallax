#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.215 01시 후보 탐색 2 — 초점 표시(Tab 순회) · 화면 전환 애니메이션 · 모달 Esc/초점 복귀 · 앵커 머리 가림."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
out = {}

FOC = r"""() => { const a=document.activeElement; if(!a||a===document.body) return null; const cs=getComputedStyle(a); const r=a.getBoundingClientRect();
  return {tag:a.tagName, id:a.id||'', cls:(a.className||'').toString().slice(0,34), outline:cs.outlineStyle+' '+cs.outlineWidth, oc:cs.outlineColor, shadow:cs.boxShadow!=='none'?cs.boxShadow.slice(0,40):'', y:Math.round(r.top), t:(a.innerText||a.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim().slice(0,20)}; }"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    # 1) 초점 표시 — 키보드 Tab 순회
    for path, st, w, h, mob in [('mobile.html', 'today', 390, 844, True), ('mobile.html', 'catalog', 390, 844, True),
                                 ('mobile.html', 'live', 390, 844, True), ('desktop.html', 'calendar', 1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, path, '#' + st, viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        pg.evaluate("()=>{ window.scrollTo(0,0); document.body.focus(); }")
        seen, nofocus = [], []
        for i in range(70):
            pg.keyboard.press('Tab'); pg.wait_for_timeout(25)
            f = pg.evaluate(FOC)
            if not f: continue
            key = (f['tag'], f['id'], f['cls'], f['t'][:10])
            if key in [x[0] for x in seen]: continue
            okf = (f['outline'].split(' ')[1] not in ('0px', '')) or f['shadow'] not in ('', 'none')
            seen.append((key, okf, f['outline'], f['oc']))
            if not okf: nofocus.append(f)
        out['focus_%s_%d' % (st, w)] = {'n': len(seen), 'nofocus': nofocus[:30]}
        ctx.close()

    # 2) 화면 전환 애니메이션
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    tr = pg.evaluate("""()=>{ const a=document.querySelector('main > section[data-view].is-active');
      const cs=getComputedStyle(a); const sec=getComputedStyle(document.querySelector('main'));
      return {anim:cs.animationName+' '+cs.animationDuration, trans:cs.transition, op:cs.opacity, tr2:getComputedStyle(document.documentElement).getPropertyValue('--t-med')||''}; }""")
    pg.evaluate("()=>{ location.hash='#calendar'; }")
    pg.wait_for_timeout(30)
    tr2 = pg.evaluate("""()=>{ const a=document.querySelector('main > section[data-view].is-active'); const cs=getComputedStyle(a);
      return {anim:cs.animationName+' '+cs.animationDuration, trans:cs.transition, op:cs.opacity}; }""")
    pg.wait_for_timeout(500)
    # reduced motion
    pg.emulate_media(reduced_motion='reduce')
    pg.evaluate("()=>{ location.hash='#sites'; }"); pg.wait_for_timeout(30)
    tr3 = pg.evaluate("""()=>{ const a=document.querySelector('main > section[data-view].is-active'); const cs=getComputedStyle(a); return {anim:cs.animationName+' '+cs.animationDuration, trans:cs.transition}; }""")
    out['transition'] = {'active': tr, 'after_30ms': tr2, 'reduce': tr3}
    ctx.close()

    # 3) 모달 — 도감 카드 상세, Esc, 초점 복귀
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const c=document.querySelector('#panelObjects .obj-card'); if(c) c.click(); }")
    pg.wait_for_timeout(900)
    m1 = pg.evaluate("""()=>{ const dlgs=[...document.querySelectorAll('[role=dialog]')].filter(d=>{const r=d.getBoundingClientRect(); return r.width>20 && r.height>20 && !d.closest('[hidden]');});
      const d=dlgs[0]; if(!d) return JSON.stringify(null);
      const cs=getComputedStyle(d); const wrap=d.closest('.modal, .sd-panel, .modal-wrap, [hidden]')||d.parentElement;
      const active=document.activeElement;
      return JSON.stringify({n:dlgs.length, id:d.id, cls:(d.className||'').slice(0,30), hidden:wrap.hidden===true, wrapCls:(wrap.className||'').slice(0,30), activeTag:active.tagName, inDlg:d.contains(active), modal:d.getAttribute('aria-modal'), label:d.getAttribute('aria-labelledby')||d.getAttribute('aria-label')||''}); }""")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(700)
    m2 = pg.evaluate("""()=>{ const dlgs=[...document.querySelectorAll('[role=dialog]')].filter(d=>{const r=d.getBoundingClientRect(); return r.width>20 && r.height>20;}); const a=document.activeElement;
      return JSON.stringify({open:dlgs.length, activeTag:a.tagName, activeCls:(a.className||'').toString().slice(0,30), activeT:(a.innerText||'').trim().slice(0,20)}); }""")
    out['modal_obj'] = {'open': m1, 'after_esc': m2}
    ctx.close()

    # 4) 앵커(#science 등) 로 스크롤 시 머리글 가림
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ location.hash='#science'; }"); pg.wait_for_timeout(1200)
    an = pg.evaluate("""()=>{ const el=document.getElementById('science'); const head=document.getElementById('siteHeader'); const r=el.getBoundingClientRect(); const hr=head?head.getBoundingClientRect():null;
      const h2=el.querySelector('h2, h1'); const h2r=h2?h2.getBoundingClientRect():null;
      return JSON.stringify({headBottom:hr?Math.round(hr.bottom):null, elTop:Math.round(r.top), h2Top:h2r?Math.round(h2r.top):null, scrollY:Math.round(scrollY)}); }""")
    out['anchor'] = an
    ctx.close()
    br.close()

print(json.dumps(out, ensure_ascii=False, indent=1)[:6000])
pathlib.Path('/workspace/tools-out/probe2_v3216.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')

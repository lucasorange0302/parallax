#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.207 실측 — ① ☰ 더보기 메뉴 키보드 · ② 밤하늘 달력 격자 키보드 · ③ 허브 탭 Home/End · ④ 문구·마감."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)
ACT = "()=>{const a=document.activeElement; return a?{tag:a.tagName,id:a.id,cls:(a.className||'').toString().slice(0,30),t:(a.innerText||a.getAttribute('aria-label')||a.placeholder||'').trim().replace(/\\s+/g,' ').slice(0,24),inMenu:!!(a.closest&&a.closest('#moreMenu'))}:null;}"
def J(x): return json.loads(x) if isinstance(x,str) else x

def menu_probe(br, base, path, vp, mob, opener):
    ctx, pg, errs = T.open_page(br, base, path, '#today', viewport=vp, mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    out = {}
    pg.evaluate("(s)=>{ document.querySelector(s).focus(); }", opener)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    out['open'] = pg.evaluate("()=>({hidden:document.getElementById('moreMenu').hidden, exp:document.getElementById('btnMore').getAttribute('aria-expanded'), tExp:(document.getElementById('tabMore')||{}).getAttribute?document.getElementById('tabMore').getAttribute('aria-expanded'):null})")
    out['focus_after_open'] = pg.evaluate(ACT)
    seq = []
    for k in ['ArrowDown','ArrowDown','ArrowDown','ArrowUp','End','Home','ArrowDown']:
        pg.keyboard.press(k); pg.wait_for_timeout(70)
        a = pg.evaluate(ACT); seq.append([k, a['id'] or a['cls'] or a['tag'], a['t'][:16], a['inMenu']])
    out['arrows'] = seq
    out['arrows_in_menu'] = sum(1 for x in seq if x[3])
    # Tab 30 times — count outside menu while open
    out_cnt = 0; first_out = []
    for i in range(30):
        pg.keyboard.press('Tab'); pg.wait_for_timeout(30)
        a = pg.evaluate(ACT)
        if not a['inMenu']:
            out_cnt += 1
            if len(first_out) < 3: first_out.append([i+1, a['id'] or a['cls'] or a['tag']])
    out['tab_out'] = out_cnt; out['tab_out_first'] = first_out
    # scroll reset: scroll menu then Escape, reopen
    pg.evaluate("()=>{ const m=document.getElementById('moreMenu'); m.scrollTop = 500; }")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(320)
    out['esc_hidden'] = pg.evaluate("()=>document.getElementById('moreMenu').hidden")
    out['esc_focus'] = pg.evaluate(ACT)
    pg.evaluate("(s)=>{ document.querySelector(s).focus(); }", opener)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    out['reopen_scroll'] = pg.evaluate("()=>document.getElementById('moreMenu').scrollTop")
    out['reopen_focus'] = pg.evaluate(ACT)
    # menu link Enter navigation → focus heading?
    pg.evaluate("()=>{ document.querySelector('#moreMenu a[href=\"#calendar\"]').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
    out['after_nav'] = pg.evaluate(ACT)
    out['nav_hash'] = pg.evaluate("()=>location.hash")
    out['errs'] = errs[:2]
    ctx.close()
    return out

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = (None, BASE) if REMOTE else T.local_server()
    try:
        res = {}
        for tag, path, vp, mob, op in [('390', 'mobile.html', (390,844), True, '#tabMore'),
                                       ('768', 'desktop.html', (768,1024), False, '#btnMore'),
                                       ('1280', 'desktop.html', (1280,800), False, '#btnMore')]:
            res['menu_'+tag] = menu_probe(br, base, path, vp, mob, op)
        # menu chip sizes & ver-now font at 390
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390,844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1500)
        pg.click('#tabMore'); pg.wait_for_timeout(420)
        res['chips'] = J(pg.evaluate("""()=>{ const c=[...document.querySelectorAll('#moreMenu .mv-chip')].map(e=>{const r=e.getBoundingClientRect(); return {t:e.innerText.trim().slice(0,10), h:Math.round(r.height), w:Math.round(r.width)};});
          const vn=document.querySelector('#moreMenu .ver-now'); const cs=vn?getComputedStyle(vn):null;
          const items=[...document.querySelectorAll('#moreMenu .more-item')].filter(e=>e.getClientRects().length);
          const minH=Math.min(...items.map(e=>e.getBoundingClientRect().height));
          return JSON.stringify({chips:c, verNow: cs?Math.round(parseFloat(cs.fontSize)*100)/100:null, menuItemMinH: Math.round(minH)}); }"""))
        ctx.close()

        # calendar keyboard 390 & 1280
        for tag, path, vp, mob in [('390','mobile.html',(390,844),True), ('1280','desktop.html',(1280,800),False)]:
            ctx, pg, errs = T.open_page(br, base, path, '#calendar', viewport=vp, mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
            pg.wait_for_timeout(1900)
            lab = "()=>{const a=document.activeElement; return (a.getAttribute('aria-label')||a.className||a.tagName).slice(0,26);}"
            info = J(pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#skcGrid button.skc-day')]; return JSON.stringify({days:b.length, tab0:b.filter(x=>x.tabIndex===0).map(x=>x.getAttribute('data-skc')), tabNeg:b.filter(x=>x.tabIndex===-1).length}); }"""))
            pg.evaluate("()=>{ const c=document.querySelector('#skcGrid button.skc-day[tabindex=\"0\"]'); if(c) c.focus(); }")
            f0 = pg.evaluate(lab)
            seq = []
            for k in ['ArrowRight','ArrowRight','ArrowDown','ArrowLeft','ArrowUp','End','Home']:
                pg.keyboard.press(k); pg.wait_for_timeout(70); seq.append([k, pg.evaluate(lab)])
            # PageDown month
            pg.keyboard.press('PageDown'); pg.wait_for_timeout(500)
            pgd = {'label': pg.evaluate("()=>document.getElementById('skcLabel').textContent"), 'focus': pg.evaluate(lab), 'month': pg.evaluate("()=>OneulBam.skyCal().month")}
            pg.keyboard.press('PageUp'); pg.wait_for_timeout(500)
            pgu = {'label': pg.evaluate("()=>document.getElementById('skcLabel').textContent"), 'focus': pg.evaluate(lab)}
            # Tab count from grid: Tab once → activeElement still in grid? then tab again
            pg.evaluate("()=>{ const c=document.querySelector('#skcGrid button.skc-day[tabindex=\"0\"]'); if(c) c.focus(); }")
            pg.keyboard.press('Tab'); pg.wait_for_timeout(100)
            tb1 = pg.evaluate("()=>{const a=document.activeElement; return {inGrid: !!a.closest('#skcGrid'), tag:a.tagName, cls:(a.className||'').toString().slice(0,24), t:(a.innerText||'').trim().slice(0,16)};}")
            res['cal_'+tag] = {'info': info, 'f0': f0, 'seq': seq, 'pgdn': pgd, 'pgup': pgu, 'tab1': tb1, 'errs': errs[:2]}
            ctx.close()

        # hub tabs Home/End
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390,844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1500)
        pg.evaluate("()=>{ document.querySelector('#hubTab-learn').focus(); }")
        hs = []
        for k in ['End','Home','ArrowRight','ArrowLeft']:
            pg.keyboard.press(k); pg.wait_for_timeout(90); hs.append([k, pg.evaluate("()=>document.activeElement.id")])
        res['hub_tabs'] = hs
        ctx.close()

        # copy strings & lengths
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390,844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
        pg.wait_for_timeout(1700)
        res['cc_hint'] = pg.evaluate("()=>{ const e=document.querySelector('#cloudChartBox .cc-hint, .cc-hint'); return e?e.innerText:''; }")
        print(json.dumps(res, ensure_ascii=False, indent=1))
        pathlib.Path('/workspace/tmp/v3207/after_probe.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
        ctx.close()
    finally:
        br.close()
        if srv: srv.shutdown()

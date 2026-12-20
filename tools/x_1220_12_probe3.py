#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.210 후보 — 겹침 창 열기/닫기 초점 · 토스트 자리 · 결과 수 알림."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
OUT = pathlib.Path('/workspace/tmp/v3210'); OUT.mkdir(parents=True, exist_ok=True)
res = {}

ACT = """() => { const a=document.activeElement; const dlg=document.querySelector('[role=dialog][aria-modal=true]:not([hidden])') || [...document.querySelectorAll('[role=dialog][aria-modal=true]')].find(x=>x.getClientRects().length);
  return {tag:a.tagName, id:a.id||null, cls:(a.className||'').toString().slice(0,30), inDlg: !!(dlg && dlg.contains(a)), dlgLab: dlg ? (dlg.getAttribute('aria-label')||dlg.getAttribute('aria-labelledby')||'') : null, dlgId: dlg ? (dlg.id || (dlg.closest('[id]')||{}).id || null) : null}; }"""

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])

    # ---- 1. toast vs bottom nav at 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    t = pg.evaluate("""() => { const t=document.getElementById('toast'); t.textContent='토스트 시험 문장'; t.classList.add('show');
      const r=t.getBoundingClientRect(); const nav=document.querySelector('nav.bottom-nav, .bottom-nav, #tabBar, .tabbar');
      const nb = nav ? nav.getBoundingClientRect() : null;
      const cs=getComputedStyle(t);
      return {toast:[Math.round(r.top),Math.round(r.bottom),Math.round(r.left),Math.round(r.right)], nav: nb?[Math.round(nb.top),Math.round(nb.bottom)]:null, pos:cs.position, z:cs.zIndex, overlap: nb ? Math.max(0, Math.min(r.bottom, nb.bottom)-Math.max(r.top, nb.top)) : null}; }""")
    res['toast'] = t
    ctx.close()

    # ---- 2. dialogs: open → focus inside? ; Escape → closed? focus back?
    def check(name, setup, opener, closer='Escape'):
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        setup(pg)
        pg.wait_for_timeout(800)
        o0 = pg.evaluate(ACT)
        if closer == 'Escape':
            pg.keyboard.press('Escape'); pg.wait_for_timeout(350)
        else:
            pg.evaluate(closer); pg.wait_for_timeout(350)
        o1 = pg.evaluate(ACT)
        res[name] = {'open': o0, 'after': o1, 'errs': errs[:2]}
        print(name, json.dumps(res[name], ensure_ascii=False))
        ctx.close()

    def s_catalog(pg):
        pg.evaluate("()=>{ location.hash='#catalog'; }"); pg.wait_for_timeout(900)
        pg.locator('.obj-card').first.click()
    check('object_detail', s_catalog, '.obj-card')

    def s_nightcard(pg):
        pg.locator('#btnNightCard').click()
    check('night_card', s_nightcard, '#btnNightCard')

    def s_share(pg):
        pg.evaluate("()=>{ if (window.SkyApp && SkyApp.shareCard) SkyApp.shareCard(); }")
    check('share_card', s_share, '')

    def s_glossary(pg):
        pg.evaluate("()=>{ location.hash='#glossary'; }"); pg.wait_for_timeout(900)
        pg.locator('#glossaryList button, #glossaryList .gloss-item, #glossaryList [role=button]').first.click()
    check('glossary_item', s_glossary, '')

    def s_mysky(pg):
        pg.evaluate("()=>{ location.hash='#mysky'; }"); pg.wait_for_timeout(900)
        pg.locator('.ms-card').first.click()
    check('mysky_detail', s_mysky, '.ms-card')

    def s_board(pg):
        pg.evaluate("()=>{ location.hash='#board'; }"); pg.wait_for_timeout(1400)
        pg.locator('.bd-post').first.click()
    check('board_post', s_board, '.bd-post')

    def s_news(pg):
        pg.evaluate("()=>{ location.hash='#news'; }"); pg.wait_for_timeout(1800)
        pg.locator('.news-card').first.click()
    check('news_detail', s_news, '.news-card')

    def s_feedback(pg):
        pg.evaluate("()=>{ if (window.SkyFeedback && SkyFeedback.open) SkyFeedback.open(); else { const b=[...document.querySelectorAll('a,button')].find(x=>/의견|피드백/.test(x.textContent)); if(b) b.click(); } }")
    check('feedback', s_feedback, '')

    def s_lic(pg):
        pg.evaluate("()=>{ location.hash='#manual'; }"); pg.wait_for_timeout(900)
        pg.evaluate("()=>{ const b=[...document.querySelectorAll('button,a')].find(x=>/라이선스|출처/.test(x.textContent)); if(b){ b.scrollIntoView(); b.click(); } }")
    check('licenses', s_lic, '')

    # ---- 3. count elements aria
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    cnt = {}
    for st, sel in [('catalog', '#catalogCount'), ('sites', '#siteCount'), ('mysky', '#msCount'), ('glossary', '#glossCount'), ('board', '#bdCount'), ('spacearchive', '#saCount'), ('news', '#newsStatus'), ('notices', '#ntStats')]:
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st); pg.wait_for_timeout(900 if st not in ('news',) else 1600)
        cnt[st] = pg.evaluate("(s)=>{ const e=document.querySelector(s); if(!e) return null; return {t:e.textContent.trim().slice(0,30), live:e.getAttribute('aria-live'), role:e.getAttribute('role')}; }", sel)
    res['counts'] = cnt
    print('counts', json.dumps(cnt, ensure_ascii=False))
    ctx.close()
    br.close()

(OUT / 'probe_dialogs.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')

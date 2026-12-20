import json, sys
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright
BASE='https://parallax-kr.vercel.app'
JS = r"""(root) => { const R = document.querySelector(root); if (!R) return '[]'; const out = [];
  R.querySelectorAll('input, select, textarea').forEach(el => {
    if (['checkbox','radio','range','hidden','file'].indexOf(el.type) >= 0) return;
    if (el.closest('[hidden]')) return; const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const cs = getComputedStyle(el); const fs = parseFloat(cs.fontSize);
    out.push({id: el.id, tag: el.tagName, fs: Math.round(fs*100)/100, cls: (el.className||'').toString().slice(0,26), ph: el.placeholder||''});
  }); return JSON.stringify(out); }"""
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390,844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden=true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.click('#tabMore'); pg.wait_for_timeout(400)
    print('moreMenu', pg.evaluate(JS, '#moreMenu'))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    # auth modal
    pg.evaluate("()=>{ if(window.Auth && Auth.open) Auth.open(); else { const b=document.querySelector('[data-auth-open], #btnLogin'); if(b) b.click(); } }"); pg.wait_for_timeout(500)
    print('auth', pg.evaluate("()=>({open: !!document.querySelector('#authModal:not([hidden])')})"), pg.evaluate(JS, '#authModal'))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    # feedback
    pg.evaluate("()=>{ const b=document.querySelector('#moreMenu [data-open=feedback]'); if(window.Feedback) Feedback.open(); else if(b) b.click(); }"); pg.wait_for_timeout(500)
    print('feedback', pg.evaluate(JS, '#feedbackDrawer'))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    # share
    pg.evaluate("()=>{ const b=document.querySelector('#btnShareTop'); if(b) b.click(); }"); pg.wait_for_timeout(500)
    print('share', pg.evaluate("()=>!!document.querySelector('.bwshare')"), pg.evaluate(JS, '.bwshare'))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    ctx.close(); br.close()

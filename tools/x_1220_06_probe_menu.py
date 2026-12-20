#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.206 실서버 ☰ 더보기 키보드·접근성 실측."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = 'https://parallax-kr.vercel.app'
ACT = "() => { const a = document.activeElement; return a ? {tag: a.tagName, id: a.id, cls: (a.className||'').toString().slice(0,40), t: (a.innerText||a.getAttribute('aria-label')||a.placeholder||'').trim().replace(/\\s+/g,' ').slice(0,30), inMenu: !!(a.closest && a.closest('#moreMenu'))} : null; }"

def probe(br, path, vp, mob, opener):
    ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=vp, mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    out = {}
    # open via keyboard: focus opener, press Enter
    pg.evaluate("(s) => { document.querySelector(s).focus(); }", opener)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(450)
    out['open'] = pg.evaluate("() => ({hidden: document.getElementById('moreMenu').hidden, exp: document.getElementById('btnMore').getAttribute('aria-expanded')})")
    out['after_open_focus'] = pg.evaluate(ACT)
    seq = []
    for key in ['ArrowDown', 'ArrowDown', 'ArrowDown', 'ArrowUp', 'End', 'Home', 'ArrowDown']:
        pg.keyboard.press(key); pg.wait_for_timeout(80)
        a = pg.evaluate(ACT); seq.append([key, a['id'] or a['cls'] or a['tag'], a['t'][:18], a['inMenu']])
    out['arrows'] = seq
    # count visible menuitem-able elements and tabbables inside menu
    out['items'] = pg.evaluate("""() => { const m = document.getElementById('moreMenu');
      const vis = el => el.getClientRects().length && !el.closest('[hidden]');
      const focusables = [...m.querySelectorAll('a[href],button,input,[tabindex]')].filter(vis).filter(e => !e.disabled && e.tabIndex >= 0);
      return JSON.stringify({total: m.querySelectorAll('.more-item').length,
        menuitem: m.querySelectorAll('[role=menuitem],[role=menuitemcheckbox]').length,
        focusables: focusables.map(e => ({tag:e.tagName, id:e.id, cls:(e.className||'').toString().slice(0,24), t:(e.innerText||e.placeholder||'').trim().replace(/\\s+/g,' ').slice(0,20), role: e.getAttribute('role')})),
        searchInsideMenu: !!m.querySelector('input[type=search]'),
        listRole: m.querySelector('.mf-list') ? m.querySelector('.mf-list').getAttribute('role') : null,
        menuRole: m.getAttribute('role'), menuLabel: m.getAttribute('aria-label'),
        ariaControls: document.getElementById('btnMore').getAttribute('aria-controls'),
        hasActivedescendant: m.hasAttribute('aria-activedescendant')}); }""")
    out['items'] = json.loads(out['items'])
    # Tab sequence from opened state
    tabseq = []
    for _ in range(8):
        pg.keyboard.press('Tab'); pg.wait_for_timeout(70)
        a = pg.evaluate(ACT); tabseq.append([a['tag'], a['id'] or a['cls'] or '', a['t'][:16], a['inMenu']])
    out['tabseq'] = tabseq
    # menu scroll metrics
    out['scroll'] = pg.evaluate("() => { const m = document.getElementById('moreMenu'); const r = m.getBoundingClientRect(); return {top: Math.round(r.top), bottom: Math.round(r.bottom), vh: innerHeight, sh: m.scrollHeight, ch: m.clientHeight, scrollable: m.scrollHeight > m.clientHeight + 1}; }")
    # Escape from inside returns focus?
    pg.keyboard.press('Escape'); pg.wait_for_timeout(350)
    out['after_esc'] = pg.evaluate(ACT)
    out['esc_hidden'] = pg.evaluate("() => document.getElementById('moreMenu').hidden")
    out['errs'] = errs[:3]
    ctx.close()
    return out

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    res = {}
    res['390_tabMore'] = probe(br, 'mobile.html', (390, 844), True, '#tabMore')
    res['1280_btnMore'] = probe(br, 'desktop.html', (1280, 800), False, '#btnMore')
    res['768_btnMore'] = probe(br, 'desktop.html', (768, 1024), False, '#btnMore')
    br.close()
    print(json.dumps(res, ensure_ascii=False, indent=1))
    pathlib.Path('/workspace/tmp/v3207/menu_probe.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')

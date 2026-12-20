#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.203 실서버 — 겹침 창(모달·시트)의 키보드 갇힘·초점 복귀 실측."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'before'
if MODE == 'before':
    BASE = 'https://parallax-kr.vercel.app'; srv = None
else:
    srv, BASE = T.local_server()

OUT = pathlib.Path('/workspace/tmp/v3204_probe'); OUT.mkdir(parents=True, exist_ok=True)

ACTIVE = r"""() => {
  const a = document.activeElement;
  const d = a && a.closest ? a.closest('[role=dialog], .modal, .bd-modal, .ms-modal, .lic, .bwshare, .more-menu, .fd, .au-wrap, .pwa-sheet, [class*=sheet]') : null;
  return JSON.stringify({
    tag: a ? a.tagName : '', id: a && a.id || '', cls: a && (a.className || '').toString().slice(0, 40),
    txt: a ? (a.innerText || a.getAttribute('aria-label') || a.getAttribute('placeholder') || '').trim().replace(/\s+/g, ' ').slice(0, 24) : '',
    inDialog: !!d, dlg: d ? (d.id || d.className.toString().slice(0, 30)) : '',
    anyDialog: [...document.querySelectorAll('[role=dialog]')].filter(x => x.offsetParent !== null || (x.getBoundingClientRect().width > 0 && getComputedStyle(x).visibility !== 'hidden')).map(x => x.id || (x.className || '').toString().slice(0, 24))
  });
}"""

VISIBLE = r"""() => {
  const ids = ['modal', 'nightCardModal', 'newsModal', 'licOverlay', 'moreMenu', 'bdModal', 'msModal', 'bdForm', 'msForm', 'auModal', 'fbOverlay', 'feedbackOverlay', 'shareCard', 'bwshare'];
  const out = {};
  document.querySelectorAll('[role=dialog], .modal, .bd-modal, .ms-modal, .lic, .bwshare, .more-menu').forEach(e => {
    const r = e.getBoundingClientRect();
    if (e.hidden) return;
    if (getComputedStyle(e).display === 'none' || getComputedStyle(e).visibility === 'hidden') return;
    out[e.id || (e.className || '').toString().slice(0, 30)] = true;
  });
  return JSON.stringify(out);
}"""

JOBS = [
    # name, state, opener js, overlay selector (for containment check via closest)
    ('modal', 'today', """() => { const e = document.querySelector('#heroTop3 .top3-item') || document.querySelector('#top3 .top3-item, .top3-item'); e && e.focus(); }""", '#modal', 'Enter'),
    ('nightCard', 'today', """() => { const b = document.querySelector('#btnNightCard'); if (b) b.focus(); }""", '#nightCardModal', 'click'),
    ('news', 'news', """() => { const c = document.querySelector('.news-card'); if (c) c.focus(); }""", '#newsModal', 'click'),
    ('license', 'manual', """() => { const b = document.querySelector('#manual [data-lic-open]'); if (b) b.focus(); }""", '#licOverlay', 'click'),
    ('share', 'today', """() => { window.__opener = document.querySelector('#btnSharePlan') || document.querySelector('#btnShareTop'); if (window.__opener) window.__opener.focus(); window.OneulBam.shareCard(); }""", '.bwshare', None),
    ('moremenu', 'today', """() => { const b = document.querySelector('#btnMore'); if (b) b.focus(); }""", '#moreMenu', 'click'),
    ('auth', 'mypage', """() => { const b = [...document.querySelectorAll('#mypage button, #mypage a')].find(x => /로그인/.test(x.innerText)); if (b) b.focus(); }""", '[role=dialog]', 'click'),
]

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(1280, 800, False), (390, 844, True)]:
        for name, state, focusjs, overlay, action in JOBS:
            ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#' + state, viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1500)
            if name == 'news':
                try: pg.wait_for_selector('.news-card', timeout=8000)
                except Exception: pass
                pg.wait_for_timeout(400)
            pg.evaluate(focusjs)
            pg.wait_for_timeout(200)
            before = json.loads(pg.evaluate(ACTIVE))
            if action == 'Enter':
                pg.keyboard.press('Enter')
            elif action == 'click':
                pg.keyboard.press('Enter') if False else pg.evaluate("() => { const a = document.activeElement; if (a) a.click(); }")
            pg.wait_for_timeout(700)
            opened = json.loads(pg.evaluate(VISIBLE))
            act0 = json.loads(pg.evaluate(ACTIVE))
            # 30 Tabs
            seq = []
            for i in range(30):
                pg.keyboard.press('Tab')
                a = json.loads(pg.evaluate(ACTIVE))
                seq.append(a)
            # count escapes: active element not inside the overlay
            def inside(a):
                if overlay == '[role=dialog]':
                    return a['inDialog']
                if a['dlg'] == overlay.lstrip('#.') or a['inDialog']:
                    return True
                return False
            # stricter: use element containment in page
            stay = pg.evaluate("""(sel) => {
              const el = document.querySelector(sel);
              const a = document.activeElement;
              return !!(el && a && (el.contains(a) || el === a));
            }""", overlay)
            # count during sequence via separate evaluate not tracked; approximate: escaped if last not in dialog OR any seq not inDialog
            escaped = sum(1 for a in seq if not a['inDialog'])
            pg.keyboard.press('Escape')
            pg.wait_for_timeout(400)
            afterEsc = json.loads(pg.evaluate(VISIBLE))
            actAfter = json.loads(pg.evaluate(ACTIVE))
            closed = overlay.lstrip('#.') not in afterEsc and not any(overlay.lstrip('#.') in k for k in afterEsc)
            res['%s_%s' % (name, w)] = {
                'opened': opened, 'active_before': before, 'active_after_open': act0,
                'tab_escape_steps': escaped, 'last_tab': seq[-1], 'closed_by_esc': closed,
                'focus_after_close': actAfter, 'errors': errs[:2],
            }
            print('%-9s %4d | open=%s | focus in=%s (%s) | tab-out %2d/30 | esc closed=%s | focus back=%s (%s)' % (
                name, w, ','.join(opened.keys())[:40], act0['inDialog'], act0['dlg'] or act0['tag'] + '.' + act0['cls'][:16],
                escaped, closed, actAfter['inDialog'] == before['inDialog'] and (actAfter['id'] == before['id'] or actAfter['txt'] == before['txt']),
                actAfter['id'] or actAfter['cls'][:18]), flush=True)
            ctx.close()
    br.close()
if srv: srv.shutdown()
(OUT / ('dialog_%s.json' % MODE)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.236 before/after — 모달·시트·드로어 닫기(×) 버튼 ↔ 상단 글자 겹침 전수 실측 (5기기).

  python3 tools/x_1236_07_modals.py https://parallax-kr.vercel.app before
  python3 tools/x_1236_07_modals.py local after

각 오버레이를 실제로 연 뒤, 닫기 버튼 사각형과 오버레이 안 모든 글자 줄(Range.getClientRects)의
겹침 폭(ox)·높이(oy)·면적을 잽니다. ox>0 && oy>0 이면 겹침.
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3239')
OUT.mkdir(parents=True, exist_ok=True)

DEVS = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

MEASURE = r"""(sel) => {
  const root = document.querySelector(sel);
  if (!root) return JSON.stringify({open: false});
  const hiddenAnc = (el) => { let n = el; while (n && n !== document.body) { if (n.hidden || n.getAttribute('aria-hidden') === 'true') return true; n = n.parentElement; } return false; };
  if (hiddenAnc(root)) return JSON.stringify({open: false});
  const cs0 = getComputedStyle(root);
  if (cs0.display === 'none' || cs0.visibility === 'hidden') return JSON.stringify({open: false});
  const closeSel = 'button[aria-label*="닫기"], button[aria-label*="끄기"], .modal-close, .sm-close, .li-close, .pwa-sheet-x, .ms-modal-x, .ltc-x, .lguide-x, .sd-close, .lic-x, .bd-x, .dev-x, .bwshare-close, .si-close, .bww-x, .lf-viewer-x, .krc-x, .lch-x';
  const btns = [...root.querySelectorAll(closeSel)].filter(b => {
    const r = b.getBoundingClientRect(); if (r.width < 10 || r.height < 10) return false;
    const cs = getComputedStyle(b); return cs.display !== 'none' && cs.visibility !== 'hidden' && +cs.opacity > 0 && !hiddenAnc(b);
  });
  if (!btns.length) return JSON.stringify({open: true, close: null});
  const out = [];
  for (const b of btns) {
    const br = b.getBoundingClientRect();
    const cr = {l: Math.round(br.left), t: Math.round(br.top), r: Math.round(br.right), b: Math.round(br.bottom), w: Math.round(br.width), h: Math.round(br.height)};
    if (br.width < 5 || br.height < 5) continue;
    const hits = [];
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = w.nextNode())) {
      const t = (n.nodeValue || '').trim(); if (!t) continue;
      const el = n.parentElement; if (!el) continue;
      if (el === b || b.contains(el) || el.contains(b)) continue;
      if (el.closest('[hidden]')) continue;
      const cs = getComputedStyle(el);
      if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) continue;
      if (el.closest('button') === b) continue;
      const range = document.createRange(); range.selectNodeContents(n);
      const rects = [...range.getClientRects()];
      let best = null;
      for (const r of rects) {
        const ox = Math.min(br.right, r.right) - Math.max(br.left, r.left);
        const oy = Math.min(br.bottom, r.bottom) - Math.max(br.top, r.top);
        if (ox > 0.5 && oy > 0.5) {
          const area = ox * oy;
          if (!best || area > best.area) best = {ox: Math.round(ox * 10) / 10, oy: Math.round(oy * 10) / 10, area: Math.round(area), r: {l: Math.round(r.left), t: Math.round(r.top), r: Math.round(r.right), b: Math.round(r.bottom)}};
        }
      }
      if (best) hits.push({t: t.slice(0, 28), cls: String(el.className || el.tagName).slice(0, 28), ox: best.ox, oy: best.oy, area: best.area, r: best.r});
    }
    hits.sort((a, b2) => b2.area - a.area);
    out.push({btn: String(b.className || b.getAttribute('aria-label') || '').slice(0, 28), cr, n: hits.length, hits: hits.slice(0, 6)});
  }
  return JSON.stringify({open: true, close: out});
}"""


def measure(pg, sel):
    return json.loads(pg.evaluate(MEASURE, sel))


def hide_first_visit(pg):
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")


def close_overlays(pg):
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(120)
    pg.evaluate("""()=>{ document.querySelectorAll('.modal,.space-modal,.ms-modal,.pwa-sheet,.lic-modal,.bd-modal,.bwshare,body > .bww').forEach(m=>{ if(m && !m.hidden) m.hidden = true; }); }""")
    pg.wait_for_timeout(120)


def open_case(br, base, dev, name):
    """한 기기에서 오버레이 하나를 열어 실측. 반환: 결과 dict."""
    w, h, mob = dev
    page = 'mobile.html' if mob else 'desktop.html'
    ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
    hide_first_visit(pg)
    pg.wait_for_timeout(1500)
    try:
        if name == 'newsModal':
            pg.evaluate("()=>{ location.hash='#news'; window.scrollTo(0,0); }")
            pg.wait_for_timeout(900)
            for _ in range(14):
                if pg.evaluate("()=>document.querySelectorAll('.news-card').length"):
                    break
                pg.wait_for_timeout(700)
            pg.evaluate("()=>{ const c=document.querySelector('.news-card'); if(c) c.click(); }")
            pg.wait_for_timeout(500)
            sel = '#newsModal'
        elif name == 'objModal':
            pg.evaluate("()=>{ try{ OneulBam.openObject('m42'); }catch(e){} }")
            pg.wait_for_timeout(800)
            sel = '#modal'
        elif name == 'newsModalLong':
            pg.evaluate("()=>{ location.hash='#news'; window.scrollTo(0,0); }")
            pg.wait_for_timeout(700)
            pg.evaluate("""()=>{ try{ NewsUI.open({cat:'space', site:'SpacePolicyOnline.com', date:'2026-12-23T06:09:00+09:00', url:'https://example.com/', title:'SpaceX Starship Flight 16 Lifts Off, Booster Returns for a Catch', summary:'SpaceX\u2019s 16th Starship flight demonstrated full reusability for the first time with both the Booster and Ship returning to the launch tower at Starbase, TX.'}); }catch(e){} }""")
            pg.wait_for_timeout(600)
            sel = '#newsModal'
        elif name == 'nightCardModal':
            pg.evaluate("()=>{ try{ NightCard.open(); }catch(e){} }")
            pg.wait_for_timeout(800)
            sel = '#nightCardModal'
        elif name == 'spaceModal':
            pg.evaluate("()=>{ location.hash='#spacearchive'; window.scrollTo(0,0); }")
            pg.wait_for_timeout(1200)
            pg.evaluate("()=>{ const c=document.querySelector('[data-sa-open]'); if(c) c.click(); }")
            pg.wait_for_timeout(700)
            sel = '#spaceModal'
        elif name == 'myskyPost':
            pg.evaluate("()=>{ location.hash='#mysky'; window.scrollTo(0,0); }")
            pg.wait_for_timeout(1000)
            pg.evaluate("()=>{ try{ const l=SkyBoard.list(); if(l[0]) SkyBoard.open(l[0].id); }catch(e){} }")
            pg.wait_for_timeout(700)
            sel = '#msModal'
        elif name == 'myskyForm':
            pg.evaluate("()=>{ location.hash='#mysky'; window.scrollTo(0,0); }")
            pg.wait_for_timeout(1000)
            pg.evaluate("()=>{ try{ SkyBoard.form(); }catch(e){} }")
            pg.wait_for_timeout(700)
            sel = '#msForm'
        elif name == 'pwaSheet':
            pg.evaluate("()=>{ try{ ByeolneoulPWA.showGuide('android'); }catch(e){} }")
            pg.wait_for_timeout(600)
            sel = '.pwa-sheet'
        elif name == 'cookieDrawer':
            pg.evaluate("()=>{ try{ SpaceUI.openCookie(); }catch(e){} }")
            pg.wait_for_timeout(700)
            sel = '#cookieDrawer'
        elif name == 'aiDrawer':
            pg.evaluate("()=>{ try{ SpaceUI.openAI(); }catch(e){} }")
            pg.wait_for_timeout(700)
            sel = '#aiDrawer'
        elif name == 'feedbackDrawer':
            pg.evaluate("()=>{ try{ Feedback.open(); }catch(e){} }")
            pg.wait_for_timeout(700)
            sel = '.fb-panel'
        elif name == 'licenses':
            pg.evaluate("()=>{ const b=document.querySelector('[data-lic-open]'); if(b) b.click(); }")
            pg.wait_for_timeout(700)
            sel = '#licModal, .lic-card'
        elif name == 'shareCard':
            pg.evaluate("()=>{ const b=document.querySelector('[data-share-open]'); if(b) b.click(); }")
            pg.wait_for_timeout(600)
            sel = '.bwshare-card'
        elif name == 'boardPost':
            pg.evaluate("()=>{ location.hash='#board'; window.scrollTo(0,0); }")
            pg.wait_for_timeout(1100)
            pg.evaluate("()=>{ const b=[...document.querySelectorAll('#board button')].find(x=>/글쓰기|새 글|작성/.test(x.innerText||'')); if(b) b.click(); }")
            pg.wait_for_timeout(700)
            sel = '.bd-card'
        elif name == 'liveInfo':
            pg.evaluate("()=>{ location.hash='#live'; window.scrollTo(0,0); }")
            pg.wait_for_timeout(1300)
            pg.evaluate("()=>{ const b=document.querySelector('.live-center-card .lcc-name, .live-center-card button, #liveCenterCard button'); if(b) b.click(); }")
            pg.wait_for_timeout(700)
            sel = '.li-card'
        else:
            sel = None
        if not sel:
            return {'name': name, 'err': 'unknown case'}
        r = measure(pg, sel)
        r['name'] = name
        r['errs'] = errs[:2]
        return r
    finally:
        ctx.close()


def main():
    only = sys.argv[3] if len(sys.argv) > 3 else ''
    devs = [d for d in DEVS if (not only or '%dx%d' % (d[0], d[1]) == only)]
    res = {}
    names = ['newsModal', 'newsModalLong', 'objModal', 'nightCardModal', 'spaceModal', 'myskyPost', 'myskyForm',
             'pwaSheet', 'cookieDrawer', 'aiDrawer', 'feedbackDrawer', 'licenses', 'shareCard',
             'boardPost', 'liveInfo']
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        try:
            for dev in devs:
                key = '%dx%d' % (dev[0], dev[1])
                res[key] = {}
                for nm in names:
                    r = open_case(br, BASE, dev, nm)
                    res[key][nm] = r
                    if r.get('open') and r.get('close'):
                        worst = r['close'][0]
                        if worst['n']:
                            print(key, nm, 'OVERLAP', json.dumps({'btn': worst['btn'], 'cr': worst['cr'], 'hits': worst['hits'][:2]}, ensure_ascii=False), flush=True)
                        else:
                            print(key, nm, 'no-overlap', worst['btn'], worst['cr']['w'], 'x', worst['cr']['h'], flush=True)
                    else:
                        print(key, nm, 'NOT OPEN / no close', json.dumps(r, ensure_ascii=False)[:160], flush=True)
                # 2차: 닫기 버튼과 겹치는지 외에, 상단 글자 요소의 요약도 보관
        finally:
            br.close()
        if SRV:
            SRV.shutdown()
    jf = OUT / ('modals_%s.json' % TAG)
    if only and jf.exists():
        prev = json.loads(jf.read_text(encoding='utf-8'))
        prev.update(res)
        res = prev
    jf.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    total = 0
    for dev, v in res.items():
        for nm, r in v.items():
            if r.get('open') and r.get('close'):
                total += sum(1 for b in r['close'] if b['n'])
    print('=== modals', TAG, 'overlaps', total)


main()

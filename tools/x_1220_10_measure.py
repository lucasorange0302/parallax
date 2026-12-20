#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.209 전/후 실측 — 로그인 탭·갤러리 썸네일 크기, 화살표, 페이드 재생 상태."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

MODE = sys.argv[1] if len(sys.argv) > 1 else 'local'
OUT = pathlib.Path('/workspace/tmp/v3209'); OUT.mkdir(parents=True, exist_ok=True)
if MODE == 'live':
    base = 'https://parallax-kr.vercel.app'; srv = None
else:
    srv, base = T.local_server()

res = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('[data-au-in]')].filter(e=>e.getClientRects().length)[0]; b.click(); }")
    pg.wait_for_timeout(500)
    res['auth'] = json.loads(pg.evaluate("""()=>{ const tabs=[...document.querySelectorAll('.au-tab')];
      const box=t=>{const r=t.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)];};
      const cs=getComputedStyle(tabs[0]);
      return JSON.stringify({tabs:tabs.length, h:tabs.map(box), tabIdx:tabs.map(t=>t.tabIndex),
        transition:cs.transitionProperty+'|'+cs.transitionDuration, minH:cs.minHeight});}"""))
    ctx.close()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ document.querySelector('.obj-card').click(); }")
    pg.wait_for_timeout(1000)
    for _ in range(18):
        n = pg.evaluate("()=>{ const f=document.querySelector('#modalBody .sg'); return f? +(f.getAttribute('data-loaded')||0): 0; }")
        if n and n >= 3: break
        pg.wait_for_timeout(450)
    pg.wait_for_timeout(700)
    res['gal'] = json.loads(pg.evaluate("""()=>{ const f=document.querySelector('#modalBody .sg');
      const th=[...f.querySelectorAll('.sg-thumb')]; const box=t=>{const r=t.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)];};
      const a=f.querySelector('.sg-prev'); const cs=getComputedStyle(th[0]);
      const im=f.querySelector('.sg-img'); const an=im.getAnimations();
      return JSON.stringify({thumbs:th.length, box:th.map(box), tabIdx:th.map(t=>t.tabIndex),
        arrow:a?box(a):null, transition:cs.transitionProperty+'|'+cs.transitionDuration,
        animBefore: an.length?an[0].playState+':'+Math.round(an[0].currentTime||0):'none'});}"""))
    # click next thumb, measure fade animation state after
    pg.evaluate("()=>{ document.querySelector('#modalBody .sg-thumb[data-i=\"1\"]').click(); }"); pg.wait_for_timeout(120)
    res['gal_anim_after_click'] = pg.evaluate("""()=>{ const im=document.querySelector('#modalBody .sg-img'); const an=im.getAnimations();
      return an.length? an[0].animationName+' '+an[0].playState+' '+Math.round(an[0].currentTime||0):'none'; }""")
    res['gal_errs'] = errs[:2]
    ctx.close()
    br.close()
if srv: srv.shutdown()
(OUT / ('measure_%s.json' % MODE)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps(res, ensure_ascii=False))

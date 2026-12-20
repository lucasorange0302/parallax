#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.193 — 눌러야 열리는 화면(모달·상세·시트) 글 덤프."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/tmp/v3193/surfaces.json')
res = {}

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    srv, base = T.local_server()

    def page(h, w=390, hh=844, mob=True, path='mobile.html', extra=None):
        ctx, pg, errs = T.open_page(br, base, path, h, viewport=(w, hh), mobile=mob, init_extra=extra)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        return ctx, pg, errs

    # 1. 도감 카드 상세 모달 (첫 카드 — 태양)
    ctx, pg, errs = page('#catalog')
    pg.evaluate("() => { const c=document.querySelector('#catalog .obj-card'); if(c) c.click(); }")
    pg.wait_for_timeout(900)
    res['catalog_modal'] = pg.evaluate("""() => { const m=[...document.querySelectorAll('.modal')].find(x=>!x.hidden);
      return m ? m.innerText.slice(0, 3000) : '(none)'; }""")
    ctx.close()

    # 2. 공지 자세히
    ctx, pg, errs = page('#notices')
    pg.evaluate("() => { const b=document.querySelector('#notices .nt-more'); if(b) b.click(); }")
    pg.wait_for_timeout(800)
    res['notice_detail'] = pg.evaluate("""() => { const m=[...document.querySelectorAll('.modal')].find(x=>!x.hidden);
      return m ? m.innerText.slice(0, 2500) : '(none)'; }""")
    ctx.close()

    # 3. 사용 설명서 줄 펼침
    ctx, pg, errs = page('#manual')
    pg.evaluate("() => { const r=[...document.querySelectorAll('#manual .mn-row')]; if(r[0]) r[0].click(); }")
    pg.wait_for_timeout(700)
    res['manual_first'] = pg.evaluate("() => document.getElementById('manual').innerText.slice(0, 3000)")
    ctx.close()

    # 4. 명소 카드 상세
    ctx, pg, errs = page('#sites')
    pg.wait_for_timeout(1200)
    pg.evaluate("() => { const c=document.querySelector('#siteGrid .site-card'); if(c) c.click(); }")
    pg.wait_for_timeout(800)
    res['site_card'] = pg.evaluate("() => { const v=[...document.querySelectorAll('section[data-view]')].find(s=>!s.hidden); return v.innerText.slice(0, 3000); }")
    ctx.close()

    # 5. 더보기 메뉴
    ctx, pg, errs = page('#today')
    pg.click('#tabMore'); pg.wait_for_timeout(500)
    res['more_menu'] = pg.evaluate("() => document.getElementById('moreMenu') ? document.getElementById('moreMenu').innerText : '(none)'")
    ctx.close()

    # 6. 기능 찾기
    ctx, pg, errs = page('#today')
    pg.click('#tabMore'); pg.wait_for_timeout(500)
    pg.fill('#siteFind', '관측'); pg.wait_for_timeout(400)
    res['sitefind'] = pg.evaluate("() => document.getElementById('siteFindList') ? document.getElementById('siteFindList').innerText.slice(0,1500) : '(none)'")
    ctx.close()

    # 7. D-Day 카드 클릭 토스트
    ctx, pg, errs = page('#calendar')
    pg.wait_for_timeout(700)
    pg.evaluate("() => { const c=document.querySelector('#calendar .dd-card, #ddayRailCal .dd-card'); if(c) c.click(); }")
    pg.wait_for_timeout(800)
    res['dday_toast'] = pg.evaluate("() => { const t=document.querySelector('#toast, .toast'); return t ? t.innerText : '(none)'; }")
    ctx.close()

    # 8. 마이페이지 전체
    ctx, pg, errs = page('#mypage')
    res['mypage'] = pg.evaluate("() => document.getElementById('mypage').innerText.slice(0, 4000)")
    ctx.close()

    # 9. 학습관 허브 탭별 머리글 첫 줄
    ctx, pg, errs = page('#learn')
    res['learn_tabs'] = pg.evaluate("""() => [...document.querySelectorAll('#hubLearn .hub-tab')].map(t => t.innerText.replace(/\\s+/g,' ').trim())""")
    ctx.close()

    br.close(); srv.shutdown()

OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('wrote', OUT)
for k, v in res.items():
    print('=====', k, len(v) if isinstance(v, str) else v)

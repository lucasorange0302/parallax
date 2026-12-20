#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.193 — 실서버(Vercel · GitHub Pages) 대표 스크린샷 → screenshots/v3193_remote/."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3193_remote')
OUT.mkdir(parents=True, exist_ok=True)

TARGETS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]


def hide(pg):
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.evaluate("document.documentElement.style.scrollBehavior = 'auto';")


with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for tag, BASE in TARGETS:
        if tag == 'pages':
            only = {'today', 'guide', 'mypage', 'manual'}
        else:
            only = None
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        hide(pg); pg.wait_for_timeout(2200)
        for st in ['today', 'calendar', 'sites', 'plan', 'guide', 'mypage', 'manual']:
            if only and st not in only: continue
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(1400)
            pg.screenshot(path=str(OUT / ('%s_%s_390.png' % (tag, st))))
            print('saved', tag, st, flush=True)

        # 가이드 1·3단계
        if not only:
            pg.evaluate("(s) => { location.hash = '#' + s; }", 'guide'); pg.wait_for_timeout(900)
            pg.evaluate("() => window.scrollTo(0, document.querySelector('#guide .step').getBoundingClientRect().top + window.scrollY - 90)")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / ('%s_guide_step1_390.png' % tag)))
            # 체크리스트
            pg.evaluate("(s) => { location.hash = '#' + s; }", 'plan'); pg.wait_for_timeout(1200)
            pg.evaluate("""() => { const l = [...document.querySelectorAll('#plan label, #plan li')].find(e => /일몰·천문박명/.test(e.innerText));
                if (l) window.scrollTo(0, l.getBoundingClientRect().top + window.scrollY - 300); }""")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / ('%s_plan_check_390.png' % tag)))
            # 마이페이지 관측지
            pg.evaluate("(s) => { location.hash = '#' + s; }", 'mypage'); pg.wait_for_timeout(1200)
            pg.evaluate("""() => { const s = [...document.querySelectorAll('#mpActivity *, #mypage *')].find(e => /바꿀 수 있습니다/.test(e.innerText) && e.innerText.length < 80);
                if (s) window.scrollTo(0, s.getBoundingClientRect().top + window.scrollY - 400); }""")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / ('%s_mypage_obs_390.png' % tag)))
            # 피드백 창 (마이페이지)
            pg.evaluate("() => { try { window.Feedback.open(); } catch (e) {} }")
            pg.wait_for_timeout(600)
            pg.screenshot(path=str(OUT / ('%s_feedback_mypage_390.png' % tag)))
            pg.evaluate("() => { try { window.Feedback.close(true); } catch (e) {} }")
            pg.wait_for_timeout(300)
            # 피드백 창 (계산기)
            pg.evaluate("() => { location.hash = '#lab'; }"); pg.wait_for_timeout(900)
            pg.evaluate("() => { const c = document.getElementById('fbContext'); if (c) c.value = ''; window.Feedback.open(); }")
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(OUT / ('%s_feedback_lab_390.png' % tag)))
            pg.evaluate("() => { try { window.Feedback.close(true); } catch (e) {} }")
            pg.wait_for_timeout(200)
            # 조작 사전 머리글
            pg.evaluate("() => { location.hash = '#manual'; }"); pg.wait_for_timeout(1300)
            pg.evaluate("""() => { const h = [...document.querySelectorAll('#manual .mn-h')][3];
                if (h) window.scrollTo(0, h.getBoundingClientRect().top + window.scrollY - 70); }""")
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(OUT / ('%s_manual_op_head_390.png' % tag)))
            pg.evaluate("""() => { const e = [...document.querySelectorAll('#manual .op-cat-head')][2];
                if (e) window.scrollTo(0, e.getBoundingClientRect().top + window.scrollY - 300); }""")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / ('%s_manual_op_cal_390.png' % tag)))
        ctx.close()

        if not only:
            ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
            hide(pg); pg.wait_for_timeout(2400)
            for st in ['today', 'calendar', 'guide', 'manual', 'mypage']:
                pg.evaluate("(s) => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(1400)
                pg.screenshot(path=str(OUT / ('%s_%s_1280.png' % (tag, st))))
                print('saved', tag, st, '1280', flush=True)
            ctx.close()
    br.close()
print('remote shots done')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.194 — 실서버(Vercel · GitHub Pages) 대표 스크린샷 → screenshots/v3194_remote/."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

OUT = pathlib.Path('/workspace/screenshots/v3194_remote')
OUT.mkdir(parents=True, exist_ok=True)

TARGETS = [('vercel', 'https://parallax-kr.vercel.app'), ('pages', 'https://lucasorange0302.github.io/parallax')]


def hide(pg):
    pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
    pg.evaluate("document.documentElement.style.scrollBehavior = 'auto';")


def scroll_to(pg, expr, off=70):
    pg.evaluate("(spec) => { const e = (new Function('return (' + spec + ')'))(); if (e) window.scrollTo(0, e.getBoundingClientRect().top + window.scrollY - %d); }" % off, expr)


with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for tag, BASE in TARGETS:
        only = {'today', 'manual', 'sites'} if tag == 'pages' else None
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        hide(pg)
        pg.wait_for_timeout(2200)
        for st in ['today', 'calendar', 'sites', 'plan', 'manual', 'mypage']:
            if only and st not in only:
                continue
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(1400)
            pg.screenshot(path=str(OUT / ('%s_%s_390.png' % (tag, st))))
            print('saved', tag, st, flush=True)

        if not only:
            # 설명서 「더보기 주요 기능」 — 설정 · 실행 / 도움 · 내 계정
            pg.evaluate("() => { location.hash = '#manual'; }")
            pg.wait_for_timeout(1200)
            scroll_to(pg, "([...document.querySelectorAll('#manual .mn-h')][2])", 70)
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(OUT / ('%s_manual_more_top_390.png' % tag)))
            scroll_to(pg, "([...document.querySelectorAll('#manual .mn-cat-head')][2])", 90)
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / ('%s_manual_more_setting_390.png' % tag)))
            scroll_to(pg, "([...document.querySelectorAll('#manual .mn-cat-head')][3])", 300)
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / ('%s_manual_more_help_390.png' % tag)))
            # 사용 설명서 「사용자 피드백」 줄 → 의견함
            pg.evaluate("""() => { const b = [...document.querySelectorAll('#manual .mn-block .mn-cats .mn-row')].find(e => /사용자 피드백/.test(e.innerText));
                if (b) { window.scrollTo(0, b.getBoundingClientRect().top + window.scrollY - 300); b.click(); } }""")
            pg.wait_for_timeout(700)
            pg.screenshot(path=str(OUT / ('%s_manual_feedback_390.png' % tag)))
            pg.evaluate("() => { try { window.Feedback.close(true); } catch (e) {} }")
            pg.wait_for_timeout(300)
            # 「딥스카이 확장」 줄 → ☰ 더보기
            pg.evaluate("""() => { const b = [...document.querySelectorAll('#manual .mn-block .mn-cats .mn-row')].find(e => /딥스카이 확장/.test(e.innerText));
                if (b) { window.scrollTo(0, b.getBoundingClientRect().top + window.scrollY - 300); b.click(); } }""")
            pg.wait_for_timeout(700)
            pg.screenshot(path=str(OUT / ('%s_manual_more_open_390.png' % tag)))
            ctx.close()

            # 1280 — 설명서 「더보기 주요 기능」
            ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#manual', viewport=(1280, 800), mobile=False)
            hide(pg)
            pg.wait_for_timeout(2200)
            scroll_to(pg, "([...document.querySelectorAll('#manual .mn-h')][2])", 80)
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(OUT / ('%s_manual_more_1280.png' % tag)))
            print('saved', tag, 'manual_more_1280', flush=True)
            ctx.close()
        else:
            # Pages — 설명서 설정 그룹 한 장
            pg.evaluate("() => { location.hash = '#manual'; }")
            pg.wait_for_timeout(1200)
            scroll_to(pg, "([...document.querySelectorAll('#manual .mn-cat-head')][2])", 90)
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(OUT / ('%s_manual_more_setting_390.png' % tag)))
            ctx.close()
    br.close()
print('remote shots done')

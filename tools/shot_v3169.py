#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PARALLAX v3.169 — 변경 전/후 화면 사진 (퀴즈 결과 · 복습)

  변경 전(v3.168 실서버): python3 tools/shot_v3169.py before https://parallax-kr.vercel.app
  변경 뒤(로컬 v3.169) : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \
                         python3 tools/shot_v3169.py after
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

TAG = sys.argv[1] if len(sys.argv) > 1 else 'after'
BASE = (sys.argv[2] if len(sys.argv) > 2 else '').rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3169')
OUT.mkdir(parents=True, exist_ok=True)


def open_tab(pg):
    pg.evaluate("location.hash = '#catalog'")
    pg.wait_for_timeout(700)
    pg.evaluate("() => document.getElementById('tabQuiz').click()")
    pg.wait_for_timeout(900)


def start(pg, total=5):
    pg.evaluate("(n) => document.querySelector('.quiz-count[data-count=\"' + n + '\"]').click()", total)
    pg.wait_for_timeout(220)
    pg.evaluate("() => document.getElementById('quizStart').click()")
    pg.wait_for_timeout(600)


def answer(pg, correct=False):
    info = json.loads(pg.evaluate("""() => { const s = window.ByeolQuiz.state, q = s.qs[s.i];
      return JSON.stringify({a: q.answer, c: q.choices}); }"""))
    pick = info['a'] if correct else next((c for c in info['c'] if c != info['a']), info['c'][0])
    pg.evaluate("(t) => { const b = [...document.querySelectorAll('.quiz-opt')]"
                ".find(x => x.getAttribute('data-choice') === t); if (b) b.click(); }", pick)
    pg.wait_for_timeout(140)
    pg.evaluate("() => { const n = document.getElementById('qfNext'); if (n) n.click(); }")
    pg.wait_for_timeout(170)


def play(pg, flags, limit=20):
    for i in range(limit):
        if pg.query_selector('.quiz-done'):
            break
        answer(pg, flags[i] if i < len(flags) else False)
    pg.wait_for_timeout(300)


def run(br, w, h, mob, red=False, review=False):
    page = 'mobile.html' if w < 700 else 'desktop.html'
    ctx, pg, errs = T.open_page(br, BASE or None, page, '#catalog', viewport=(w, h), mobile=mob) \
        if BASE else T.open_page(br, None, page, '#catalog', viewport=(w, h), mobile=mob)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1600)
    open_tab(pg)
    tag = '%s_%s%d%s' % (TAG, 'm' if mob else 'd', w, '_red' if red else '')
    pg.screenshot(path=str(OUT / (tag + '_quiz_intro.png')))
    start(pg, 5)
    play(pg, [])
    if red:
        pg.evaluate("() => document.body.classList.add('red')")
        pg.wait_for_timeout(400)
    pg.screenshot(path=str(OUT / (tag + '_quiz_done%s.png' % ('_red' if red else ''))), full_page=True)
    info = pg.evaluate("""() => ({btn: (document.getElementById('quizReview') || {}).textContent || null,
      ctx: (document.querySelector('.quiz-ctx-line') || {}).textContent || '',
      wrong: document.querySelectorAll('.quiz-wrong li').length})""")
    print(tag, json.dumps(info, ensure_ascii=False), errs[:1])
    if review and pg.query_selector('#quizReview'):
        pg.evaluate("() => document.getElementById('quizReview').click()")
        pg.wait_for_timeout(600)
        pg.screenshot(path=str(OUT / (tag + '_quiz_review_play.png')))
        play(pg, [True, True, True, False, False])
        pg.screenshot(path=str(OUT / (tag + '_quiz_review_partial.png')), full_page=True)
        if pg.query_selector('#quizReview'):
            pg.evaluate("() => document.getElementById('quizReview').click()")
            pg.wait_for_timeout(500)
            play(pg, [True, True])
            pg.screenshot(path=str(OUT / (tag + '_quiz_review_fixed.png')), full_page=True)
    ctx.close()


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            # 로컬일 때 open_page 의 base 를 넘기기 위해 전역을 잠시 바꿉니다
            if not BASE:
                globals()['BASE'] = base
            run(br, 390, 844, True)
            run(br, 1280, 800, False)
            if TAG in ('after', 'remote'):
                run(br, 390, 844, True, red=True, review=True)
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.168 → v3.169 — 퀴즈 「틀린 문제 다시 풀기(복습)」 · 결과 카드 마감 · 문구 단순화

  19시 야간 회차. 퀴즈 결과 화면은 「틀린 문제만 다시 보면 완성입니다」라고 말하는데
  틀린 문제를 다시 풀 방법이 없었습니다(다시 하려면 새 10문제). 이번 판에서 결과 화면의
  첫 버튼으로 「틀린 N문제 다시 풀기」를 두고, 남은 문제는 이어서 또 풀게 했습니다.
  복습 판은 최고 기록(bw.quiz.best2)·랭킹에 들어가지 않습니다.

  A 판·소스 계약   — v3.169 · 캐시 2026-12-15.4 · startReview · 기록/랭킹 제외 · 단일 파일판
  B 복습 흐름      — 결과 버튼 → 복습 화면 → 남은 문제 → 모두 고침 · 기록 불변(390 폰)
  C 기기·레드라이트 — 1280 버튼 위계 · 360/768/1280 넘침 0 · 레드라이트 붉은 톤 · 처음 화면 복귀
  D 회귀           — 20화면 × 5기기 가로 넘침 0 · 콘솔 오류 0

  로컬 : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3169.py
  실서버: python3 tools/test_v3169.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)
SHOT = pathlib.Path('/workspace/screenshots') / ('v3169_remote' if REMOTE else 'v3169')
SHOT.mkdir(parents=True, exist_ok=True)

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']


def _vnum(v):
    m = re.search(r'v(\d+)\.(\d+)', v or '')
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def _swnum(v):
    return tuple(int(x) for x in re.findall(r'\d+', v or ''))


# ------------------------------------------------------------------ A 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    qz = (ROOT / 'quiz.js').read_text(encoding='utf-8')
    cst = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')

    patch = int(re.search(r"const APP_PATCH = '(\d*)'", app).group(1) or 0)
    rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    label = 'v%d.%d' % (rel // 10, (rel % 10) * 10 + patch)
    T.ok('A1 판 표기 v3.169 이상', _vnum(label) >= _vnum('v3.169'), label)

    swv = re.search(r"var VERSION = '([^']+)'", sw).group(1)
    T.ok('A2 sw.js 캐시 2026-12-15.4 이상', _swnum(swv) >= _swnum('2026-12-15.4'), swv)

    T.ok('A3 README 머리말이 v3.169 이상', _vnum(readme.split('\n')[0]) >= _vnum('v3.169'),
         readme.split('\n')[0][:80])

    T.ok('A4 quiz.js — 복습 판 startReview() 와 상태 review',
         'function startReview()' in qz and 'review: false,' in qz and 'st.review = true;' in qz, '')

    T.ok('A5 결과 화면 — 틀린 문제가 있으면 #quizReview 버튼',
         'id="quizReview"' in qz, '')

    T.ok('A6 복습 판은 최고 기록을 저장하지 않음(saveBestRec 호출 제외)',
         'var rec = review ? null : saveBestRec(' in qz, '')

    T.ok('A7 복습 판은 랭킹 등록 폼을 만들지 않음',
         'if (!review && canRank && okTime) paintResultRank(' in qz, '')

    T.ok('A8 복습 화면 표시 — 「복습 1 / N」 · 「오답 복습」 · 기록 제외 안내',
         "(st.review ? '복습 ' : '문제 ')" in qz and "'오답 복습 · '" in qz
         and '최고 기록·랭킹에는 들어가지 않습니다' in qz, '')

    T.ok('A9 처음 화면 안내를 81자로 짧게 고쳐 씀 — 「다시 풀거나」 포함',
         '범위·난이도·문항 수를 따로 고릅니다' in qz and '다시 풀거나' in qz, '')

    T.ok('A10 styles.css — 복습 버튼 한 줄 · 결과 카드 깊이 · 개수 pill',
         '.quiz-actions .quiz-review-go { flex: 1 1 100%; }' in cst
         and 'inset 0 1px 0 rgba(255, 255, 255, .06)' in cst and '.qw-count' in cst, '')

    T.ok('A11 단일 파일판에도 복습 판이 들어감',
         'function startReview()' in single and "id=\"quizReview\"" in single, '')

    T.ok('A12 index.html 정적 판 표기 v3.169 이상',
         _vnum(re.search(r'PARALLAX (v[\d.]+)', idx).group(1)) >= _vnum('v3.169'),
         re.search(r'PARALLAX (v[\d.]+)', idx).group(1))


# ------------------------------------------------------------------ 퀴즈 조작 도우미
def open_quiz_tab(pg):
    pg.evaluate("location.hash = '#catalog'")
    pg.wait_for_timeout(700)
    pg.evaluate("() => document.getElementById('tabQuiz').click()")
    pg.wait_for_timeout(900)


def start_round(pg, total=5):
    pg.evaluate("(n) => document.querySelector('.quiz-count[data-count=\"' + n + '\"]').click()", total)
    pg.wait_for_timeout(250)
    pg.evaluate("() => document.getElementById('quizStart').click()")
    pg.wait_for_timeout(600)


def open_quiz(pg, total=5):
    open_quiz_tab(pg)
    start_round(pg, total)


def answer_one(pg, correct=False):
    info = json.loads(pg.evaluate("""() => { const s = window.ByeolQuiz.state, q = s.qs[s.i];
      return JSON.stringify({a: q.answer, c: q.choices, i: s.i, q: q.q, review: !!s.review}); }"""))
    pick = info['a'] if correct else next((c for c in info['c'] if c != info['a']), info['c'][0])
    pg.evaluate("(t) => { const b = [...document.querySelectorAll('.quiz-opt')]"
                ".find(x => x.getAttribute('data-choice') === t); if (b) b.click(); }", pick)
    pg.wait_for_timeout(150)
    pg.evaluate("() => { const n = document.getElementById('qfNext'); if (n) n.click(); }")
    pg.wait_for_timeout(180)
    return info


def play(pg, correct_flags, limit=20):
    """정해진 정오답으로 한 판을 끝까지 풉니다. correct_flags 가 짧으면 나머지는 틀립니다."""
    seen = []
    for i in range(limit):
        if pg.query_selector('.quiz-done'):
            break
        want = correct_flags[i] if i < len(correct_flags) else False
        seen.append(answer_one(pg, want))
    pg.wait_for_timeout(350)
    return seen


def best2(pg):
    return pg.evaluate("() => localStorage.getItem('bw.quiz.best2') || ''")


def result_dom(pg):
    return json.loads(pg.evaluate("""() => {
      const r = document.querySelector('.quiz-result'), rb = document.getElementById('quizReview');
      const box = (e) => { if (!e) return null; const b = e.getBoundingClientRect();
        return {x: Math.round(b.x), r: Math.round(b.right), w: Math.round(b.width), h: Math.round(b.height)}; };
      const act = document.querySelector('.quiz-actions');
      return JSON.stringify({
        has: !!r,
        review: rb ? {text: rb.textContent.trim(), box: box(rb), tag: rb.tagName, cls: rb.className} : null,
        actions: box(act),
        score: (document.querySelector('.quiz-scorebig') || {}).textContent || '',
        ctx: (document.querySelector('.quiz-ctx-line') || {}).textContent || '',
        msg: (document.querySelector('.quiz-msg') || {}).textContent || '',
        note: (document.querySelector('.quiz-best') || {}).textContent || '',
        new: (document.querySelector('.quiz-new') || {}).textContent || '',
        wrong: document.querySelectorAll('.quiz-wrong li').length,
        wrongHead: (document.querySelector('.quiz-wrong h4') || {}).textContent || '',
        rankForm: !!document.getElementById('quizNickForm'),
        rankText: (document.getElementById('quizRank') || {}).textContent || '',
        buttons: [...document.querySelectorAll('.quiz-actions button')].map(b => b.textContent.trim()),
        isReview: !!document.querySelector('.quiz-result.is-review'),
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)
      });
    }"""))


def review_dom(pg):
    return json.loads(pg.evaluate("""() => {
      const q = (s) => (document.querySelector(s) || {}).textContent || '';
      return JSON.stringify({
        step: q('.quiz-step'), ctx: q('.quiz-ctx'), note: q('.quiz-review-note'),
        prog: (document.querySelector('.quiz-prog') || {}).getAttribute ?
              document.querySelector('.quiz-prog').getAttribute('aria-label') : '',
        q: q('.quiz-q'), score: q('.quiz-score')
      });
    }"""))


# ----------------------------------------------------------------------- B 복습 흐름
def part_b(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1800)

    open_quiz_tab(pg)
    intro_lead = pg.evaluate("() => (document.querySelector('.quiz-lead') || {}).textContent || ''")
    T.ok('B0 처음 화면 안내에 「다시 풀거나」가 있고 81자 수준', '다시 풀거나' in intro_lead and 60 <= len(intro_lead) <= 90,
         {'lead': intro_lead, 'len': len(intro_lead)})
    start_round(pg, 5)

    seen = play(pg, [])                     # 5문제 모두 틀림
    dome = result_dom(pg)
    T.ok('B1 5문제를 모두 틀리면 결과 화면에 「틀린 5문제 다시 풀기」',
         dome['has'] and dome['review'] and '틀린 5문제 다시 풀기' in dome['review']['text'],
         dome['review'])
    T.ok('B2 복습 버튼이 행동 줄의 한 줄 전체(폭 ≥ 90%)이고 화면 안',
         dome['review'] and dome['actions'] and dome['review']['box']['w'] >= dome['actions']['w'] * 0.9
         and dome['review']['box']['r'] <= 390, {'btn': dome['review']['box'], 'actions': dome['actions']})
    T.ok('B3 틀린 천체 목록 5개 · 머리말 「틀린 천체 5개」',
         dome['wrong'] == 5 and '5개' in dome['wrongHead'], {'n': dome['wrong'], 'head': dome['wrongHead']})
    T.ok('B3b 첫 판(기록 없음)은 「이 조합의 첫 기록입니다」 — 0점도 최고 기록이라 적지 않음',
         '첫 기록' in dome['new'], {'new': dome['new'], 'score': dome['score']})
    pg.screenshot(path=str(SHOT / ('%sm390_quiz_done_review.png' % ('r_' if REMOTE else ''))), full_page=True)

    base_best = best2(pg)
    pg.evaluate("() => document.getElementById('quizReview').click()")
    pg.wait_for_timeout(600)
    rv = review_dom(pg)
    T.ok('B4 복습 화면 — 「복습 1 / 5」', rv['step'].startswith('복습') and '/ 5' in rv['step'], rv['step'])
    T.ok('B5 복습 화면 — 문맥 「오답 복습 · …」 · 진행바 「복습 진행」',
         '오답 복습' in rv['ctx'] and rv['prog'] == '복습 진행', rv)
    T.ok('B6 복습 안내 — 「틀린 문제만 다시 풉니다 — 최고 기록·랭킹에는 들어가지 않습니다」',
         '최고 기록' in rv['note'] and '랭킹' in rv['note'], rv['note'])
    same = set(s['q'] for s in seen)
    pg.screenshot(path=str(SHOT / ('%sm390_quiz_review_play.png' % ('r_' if REMOTE else ''))))

    # 복습 1라운드 — 3문제만 맞히고 2문제는 틀림
    rev_seen = play(pg, [True, True, True, False, False])
    T.ok('B7 복습 문제가 방금 틀린 문제와 같은 5문제(순서만 그대로)',
         [x['q'] for x in rev_seen] == [x['q'] for x in seen],
         {'review': [x['q'][:18] for x in rev_seen], 'first': [x['q'][:18] for x in seen]})
    d2 = result_dom(pg)
    T.ok('B8 일부만 고치면 「아직 틀린 천체 2개」 + 「틀린 2문제 또 풀기」',
         d2['wrong'] == 2 and '아직 틀린 천체' in d2['wrongHead']
         and d2['review'] and '틀린 2문제 또 풀기' in d2['review']['text'],
         {'wrong': d2['wrong'], 'head': d2['wrongHead'], 'btn': d2['review'] and d2['review']['text']})
    T.ok('B9 복습 결과에 「복습은 최고 기록·랭킹에 들어가지 않습니다」 · 랭킹 등록 폼 없음',
         '복습은 최고 기록' in d2['note'] and not d2['rankForm'],
         {'note': d2['note'], 'form': d2['rankForm']})
    T.ok('B10 복습 점수는 최고 기록을 덮지 않음(bw.quiz.best2 불변)', best2(pg) == base_best,
         {'before': base_best, 'after': best2(pg)})
    pg.screenshot(path=str(SHOT / ('%sm390_quiz_review_partial.png' % ('r_' if REMOTE else ''))), full_page=True)

    # 복습 2라운드 — 남은 2문제를 모두 고침
    pg.evaluate("() => document.getElementById('quizReview').click()")
    pg.wait_for_timeout(550)
    rv2 = review_dom(pg)
    T.ok('B11 「또 풀기」로 남은 2문제만 다시 (복습 1 / 2)', '/ 2' in rv2['step'], rv2['step'])
    play(pg, [True, True])
    d3 = result_dom(pg)
    T.ok('B12 모두 고치면 「틀린 2문제를 모두 고쳤습니다」 · 복습 버튼 없음',
         '모두 고쳤습니다' in d3['msg'] and d3['review'] is None and d3['wrong'] == 0,
         {'msg': d3['msg'], 'btn': d3['review'], 'wrong': d3['wrong']})
    T.ok('B13 복습을 마쳐도 최고 기록 불변 · 랭킹 등록 폼 없음',
         best2(pg) == base_best and not d3['rankForm'], {'best': best2(pg), 'form': d3['rankForm']})
    pg.screenshot(path=str(SHOT / ('%sm390_quiz_review_fixed.png' % ('r_' if REMOTE else ''))), full_page=True)

    # 처음 화면으로 돌아오면 복습 표시가 남지 않음
    pg.evaluate("() => document.getElementById('quizOther').click()")
    pg.wait_for_timeout(500)
    T.ok('B14 「범위·난이도 바꾸기」 → 처음 화면(복습 안내 없음)',
         not pg.query_selector('.quiz-review-note') and bool(pg.query_selector('#quizStart')), '')
    T.ok('B15 퀴즈 조작 중 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ---------------------------------------------------------- C 기기·레드라이트·되돌아가기
def part_c(br, base):
    # 1280 데스크톱 — 버튼 위계
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1600)
    open_quiz(pg, 5)
    play(pg, [])
    d = result_dom(pg)
    T.ok('C1 1280 데스크톱 — 복습 버튼 한 줄 · 화면 안 · 나머지 두 버튼은 아래 줄',
         d['review'] and d['actions'] and d['review']['box']['w'] >= d['actions']['w'] * 0.9
         and d['review']['box']['r'] <= 1280 and len(d['buttons']) == 3, {'btn': d['review'], 'buttons': d['buttons']})
    pg.screenshot(path=str(SHOT / ('%sd1280_quiz_done.png' % ('r_' if REMOTE else ''))))
    T.ok('C2 1280 — 결과 화면 가로 넘침 0', d['over'] == 0, d['over'])
    ctx.close()

    # 레드라이트 — 복습 버튼이 붉은 톤
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1600)
    open_quiz(pg, 5)
    play(pg, [])
    pg.evaluate("() => document.body.classList.add('red')")
    pg.wait_for_timeout(400)
    red = json.loads(pg.evaluate("""() => {
      const b = document.getElementById('quizReview');
      const card = document.querySelector('.quiz-result');
      const px = (e) => { const c = getComputedStyle(e);
        return {bg: c.backgroundColor, fg: c.color, img: c.backgroundImage.slice(0, 160)}; };
      return JSON.stringify({btn: px(b), card: px(card), pill: px(document.querySelector('.qw-count'))});
    }"""))

    def warm(c):
        m = re.findall(r'\d+', c or '')
        return len(m) >= 3 and int(m[0]) >= int(m[2])

    def no_blue(c):
        return all(int(r) >= int(b) for r, g, b in re.findall(r'rgb\((\d+), (\d+), (\d+)\)', c or ''))

    T.ok('C3 레드라이트 — 복습 버튼·개수 pill 이 붉은 톤(파란 우세 0)',
         warm(red['pill']['fg']) and no_blue(red['btn']['fg']) and no_blue(red['btn']['img'])
         and no_blue(red['pill']['bg']), red)
    pg.screenshot(path=str(SHOT / ('%sm390_quiz_done_red.png' % ('r_' if REMOTE else ''))))
    T.ok('C4 레드라이트 결과 카드 배경이 파란 면이 아님',
         no_blue(red['card']['img']) and no_blue(red['card']['bg']), red['card'])
    pg.evaluate("() => document.body.classList.remove('red')")

    # 정답을 모두 맞힌 판에는 복습 버튼이 없음
    pg.evaluate("() => document.getElementById('quizRetry').click()")
    pg.wait_for_timeout(550)
    play(pg, [True] * 6)
    d2 = result_dom(pg)
    T.ok('C5 정답을 모두 맞히면 복습 버튼이 없음', d2['review'] is None and d2['wrong'] == 0,
         {'btn': d2['review'], 'wrong': d2['wrong'], 'msg': d2['msg']})
    T.ok('C6 그 판은 최고 기록이 갱신됨(bw.quiz.best2)', best2(pg) != '', best2(pg)[:120])
    T.ok('C7 퀴즈 조작 중 콘솔 오류 0', not errs, errs[:3])
    ctx.close()

    # 폭 360·768 에서도 결과 화면 넘침 0
    for (w, h, mob, page) in [(360, 800, True, 'mobile.html'), (768, 1024, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, page, '#catalog', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1500)
        open_quiz(pg, 5)
        play(pg, [])
        d3 = result_dom(pg)
        T.ok('C8 %d폭 — 결과 화면 가로 넘침 0 · 복습 버튼 화면 안' % w,
             d3['over'] == 0 and d3['review'] and d3['review']['box']['r'] <= w,
             {'over': d3['over'], 'btn': d3['review'] and d3['review']['box']})
        ctx.close()


# ----------------------------------------------------------------------- D 회귀
def part_d(br, base):
    over, errs_all = {}, {}
    for (w, h, mob, page) in [(360, 800, True, 'mobile.html'), (390, 844, True, 'mobile.html'),
                              (768, 1024, False, 'desktop.html'), (1024, 768, False, 'desktop.html'),
                              (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        for v in VIEWS:
            pg.evaluate("(h) => { location.hash = '#' + h; }", v)
            pg.wait_for_timeout(560 if v not in ('live', 'skymap', 'sites') else 1400)
            o = pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)")
            if o:
                over[(w, v)] = o
        if errs:
            errs_all[w] = errs[:3]
        ctx.close()
    T.ok('D1 20화면 × 5기기 가로 넘침 0', not over, over)
    T.ok('D2 20화면 × 5기기 콘솔 오류 0', not errs_all, errs_all)


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        try:
            part_a()
        except Exception as e:
            T.ok('part_a 실행', False, str(e)[:300])
        for fn in (part_b, part_c, part_d):
            try:
                fn(br, base)
            except Exception as e:
                T.ok('%s 실행' % fn.__name__, False, str(e)[:300])
        br.close()
    if srv:
        srv.shutdown()
    good = sum(1 for r in T.RES if r['ok'])
    print('\n===== %d/%d 통과 (%s) =====' % (good, len(T.RES), '실서버 ' + base if REMOTE else '로컬'))
    for r in T.RES:
        if not r['ok']:
            print('FAIL', r['name'], '::', json.dumps(r['detail'], ensure_ascii=False)[:300])
    sys.exit(0 if good == len(T.RES) else 1)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.193 → v3.195 — 「설명서의 더보기 목록이 실제 ☰ 더보기와 한 줄씩 같게 · 손끝에 남은 세 곳도 답하게」

  20시 회차. 수정 전 v3.193 실서버 점검이 깨끗해(20화면 × 5기기 문제 묶음 0 ·
  audit_flows 30/30 · audit_v3152 0) 남현님 요청 ① 카드/버튼 마감과 ② 안내·정보 위계를
  실측에서 찾았습니다.

    ① 사용 설명서 「더보기 주요 기능」이 실제 ☰ 더보기 메뉴와 어긋나 있던 것 —
       · 설정 · 실행: 메뉴에 없는 「우주 쿠키」 줄이 있고, 실제 스위치 셋(딥스카이 확장 ·
         별자리 문화 · 떠다니는 우주 쿠키)은 한 줄로 뭉쳐 있었음 → 실제 메뉴 4줄 그대로
       · 도움 · 내 계정: 메뉴에 있는 「사용자 피드백」 줄이 빠져 있었음 → 넣고 누르면
         그 자리에서 의견함이 열림 (views.js manual [data-open] 에 feedback 추가)
       · 맨 위 「📘 패럴랙스 사용 설명서」 리드 줄 + 맨 아래 「앱으로 설치」 안내
         → 네 묶음 13줄 + 리드 1줄 = 14줄, 메뉴와 한 줄씩 같은 이름 · 같은 설명
    ② v3.184 뒤에도 폰에서 눌러도 반응이 없던 조작 32개 (20화면 1,204개 중) —
       · 지도 SVG 지역·명소 마커 17 (g.kr-pt — 데스크톱 hover 도 함께)
       · 관측 로그 1~5 눈금 10 (button.lf-tick)
       · 설명서 「열기」 버튼 줄 5 (button.mn-row — 앵커 줄과 같은 .955/.78)
       → v3.184 의 세 눈금 그대로, 폰 누름 무반응 32 → 0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3194.py
  실서버: python3 tools/test_v3194.py https://parallax-kr.vercel.app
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

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

GROUPS = ['관측 · 커뮤니티', '배움 · 소식', '설정 · 실행', '도움 · 내 계정']
ROWS = [
    ['관측 계획', '촬영 · 광학 계산기', '커뮤니티'],
    ['천문 학습관', '우주 소식 · 자료'],
    ['딥스카이 확장', '별자리 문화', '떠다니는 우주 쿠키', 'AI 천문 도우미'],
    ['패럴랙스 공유하기', '자료 출처 및 라이선스', '사용자 피드백', '마이페이지'],
]

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def section3(html):
    i = html.index('더보기 주요 기능')
    j = html.index('버튼 &amp; 제스처 조작 사전')
    return html[i:j]


# ---------------------------------------------------------------- A. 판·소스 계약
def part_source():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    views = (ROOT / 'views.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.195', "const APP_PATCH = '105'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-18.12', "var VERSION = '2026-12-18.12'" in sw)

    s3 = section3(idx)
    # 메뉴 묶음 머리글과 설명서 묶음 머리글 비교 (index.html 안에서)
    m_titles = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<p class="more-title">(.*?)</p>', idx)]
    m_titles = [t.replace('\U0001f517', '') for t in m_titles]
    mn_heads = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<p class="mn-cat-head">(.*?)</p>', s3)]
    ok('A3 설명서 4묶음 머리글 = ☰ 더보기 4묶음 머리글 (순서·글자)',
       mn_heads == ['🔭 관측 · 커뮤니티', '🎓 배움 · 소식', '⚙️ 설정 · 실행', '👤 도움 · 내 계정']
       and len(m_titles) == 4 and all(g in t for g, t in zip(GROUPS, m_titles)), {'mn': mn_heads, 'menu': m_titles})

    want_rows = [
        '<b>딥스카이 확장</b><small>확장 성도 11.6만 + 12~15등 2,156만 + Gaia 실시간</small>',
        '<b>별자리 문화</b><small>서양 IAU 88별자리 ↔ 동양 천상열차분야지도 312성좌</small>',
        '<b>떠다니는 우주 쿠키</b><small>화면을 떠다니는 쿠키를 보이거나 숨깁니다 · 하늘 화면에서는 숨김</small>',
        '<b>AI 천문 도우미</b><small>이 사이트의 하늘 정보로 답합니다</small>',
        '<b>사용자 피드백</b><small>버그 제보 · 기능 제안 · 칭찬</small>',
        '<b>마이페이지</b><small>로그인 / 내 정보 관리</small>',
        '<b>패럴랙스 공유하기</b><small>QR 코드 · 링크 복사 · 공유 시트</small>',
        '<b>자료 출처 및 라이선스</b><small>비상업적 학습·포트폴리오 · 외부 자료 전부</small>',
    ]
    ok('A4 설정 · 실행 = 실제 메뉴 4줄 (딥스카이 확장 · 별자리 문화 · 떠다니는 우주 쿠키 · AI 천문 도우미)',
       all(w in s3 for w in want_rows[:4])
       and s3.count('<b>딥스카이 확장</b>') == 1 and s3.count('<b>별자리 문화</b>') == 1
       and s3.count('<b>떠다니는 우주 쿠키</b>') == 1 and s3.count('<b>AI 천문 도우미</b>') == 1, '')
    ok('A5 도움 · 내 계정 — 빠져 있던 「사용자 피드백」 넣고 「마이페이지」 이름을 메뉴와 같게',
       all(w in s3 for w in want_rows[4:])
       and 'data-open="feedback"' in s3 and '<b>로그인 · 마이페이지</b>' not in s3, '')
    ok('A6 메뉴에 없는 「우주 쿠키」 줄 · 뭉쳐 있던 「딥스카이 · 별자리 문화 · 떠다니는 쿠키」 줄이 사라짐',
       '하루 한 조각 우주 상식' not in s3 and '딥스카이 · 별자리 문화 · 떠다니는 쿠키' not in s3
       and "data-open=\"cookie\"" not in s3, '')
    ok('A7 맨 위 「📘 패럴랙스 사용 설명서」 리드 줄 + 맨 아래 「앱으로 설치」 안내 · 14줄 그대로',
       'class="mn-row mn-row-lead" href="#manual"' in s3
       and '<b>패럴랙스 사용 설명서</b>' in s3
       and '맨 위 <b>「📘 패럴랙스 사용 설명서」</b>' in s3 and '「📲 앱으로 설치」' in s3
       and '더보기 주요 기능 <small>4묶음 · 14줄</small>' in s3
       and len(re.findall(r'class="mn-row(?:\s|")', s3)) == 14, s3.count('mn-row'))
    ok('A8 설정 · 실행 네 줄은 누르면 ☰ 더보기 메뉴를 연다 (data-manual-more 3 + AI data-open)',
       s3.count('data-manual-more') == 3 and s3.count('data-open="ai"') == 1
       and s3.count('data-open="feedback"') == 1 and s3.count('data-share-open') == 1
       and s3.count('data-lic-open="guide"') == 1, '')
    ok('A9 views.js — 설명서 [data-open] 가 feedback 을 그 자리에서 연다',
       "if (k === 'feedback')" in views and 'window.Feedback.open();' in views
       and views.count('window.Feedback.open') >= 1, '')
    ok('A10 styles.css — v3.195 눌림·hover 규칙 (kr-pt:active · lf-tick:active · mn-row:active · kr-pt:hover)',
       '.kr-pt:active { opacity: .72; }' in css
       and '.lf-tick:active { transform: translateX(-50%) scale(.88); opacity: .8; }' in css
       and '.mn-row:active { transform: scale(.955); opacity: .78; }' in css
       and '.kr-pt:not(.is-sel):hover .kr-halo' in css and '.mn-row-lead {' in css, '')
    ok('A11 단일 파일판에도 같은 내용', 'class="mn-row mn-row-lead" href="#manual"' in single
       and '<b>딥스카이 확장</b>' in single and '<b>사용자 피드백</b>' in single
       and ".lf-tick:active { transform: translateX(-50%) scale(.88); opacity: .8; }" in single
       and "APP_PATCH = '105'" in single, '')
    ok('A12 README 첫 절이 v3.195', readme.lstrip().startswith('## 2026-12-18 22시') and '「v3.195」' in readme[:2500],
       readme[:50])
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A13 %s 표기 v3.195' % f, '>PARALLAX v3.195</p>' in html)
    ok('A14 단일 파일판 표기 v3.195', '>PARALLAX v3.195</p>' in single)


# ---------------------------------------------------------------- Force (CDP)
STYLE_EXPR = """(() => { const e = (%s); if (!e) return '{}'; const cs = getComputedStyle(e);
  return JSON.stringify({tr: cs.transform, op: cs.opacity, bg: cs.backgroundColor, col: cs.color,
    bc: cs.borderColor, bs: cs.boxShadow, f: cs.fill, s: cs.stroke}); })()"""


class Force:
    def __init__(self, ctx, pg):
        self.pg, self.cdp = pg, ctx.new_cdp_session(pg)
        self.cdp.send('DOM.enable'); self.cdp.send('CSS.enable'); self.cdp.send('DOM.getDocument', {'depth': 0})

    def _node(self, expr):
        obj = self.cdp.send('Runtime.evaluate', {'expression': expr})['result']
        if not obj.get('objectId'):
            return None
        return self.cdp.send('DOM.requestNode', {'objectId': obj['objectId']})['nodeId']

    def set(self, expr, pseudo):
        node = self._node(expr)
        if node is None:
            return False
        self.cdp.send('CSS.forcePseudoState',
                      {'nodeId': node, 'forcedPseudoClasses': [pseudo] if pseudo else []})
        return True

    def diff_expr(self, expr, pseudo):
        b = json.loads(self.pg.evaluate(STYLE_EXPR % expr))
        node = self._node(expr)
        if node is None:
            return {}
        self.cdp.send('CSS.forcePseudoState',
                      {'nodeId': node, 'forcedPseudoClasses': [pseudo] if pseudo else []})
        a = json.loads(self.pg.evaluate(STYLE_EXPR % expr))
        self.cdp.send('CSS.forcePseudoState', {'nodeId': node, 'forcedPseudoClasses': []})
        return {k: (b[k], a.get(k)) for k in b if b[k] != a.get(k)}


LIST = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  vis.forEach(v => {
    v.querySelectorAll('button, a, [role=button], summary').forEach(e => {
      if (e.closest('[hidden]')) return;
      if (e.closest('details:not([open])') && e.tagName !== 'SUMMARY' && !e.closest('summary')) return;
      const r = e.getBoundingClientRect(); if (r.width < 6 || r.height < 6) return;
      const cs = getComputedStyle(e);
      if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
      out.push({tag: e.tagName.toLowerCase(),
                cls: (e.className || '').toString().slice(0, 44),
                name: (e.getAttribute('aria-label') || e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 30)});
    });
  });
  return JSON.stringify(out);
}"""


def part_390(br, base):
    # ---------------- B1–B8 사용 설명서 「더보기 주요 기능」 = 실제 ☰ 더보기
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    d = json.loads(pg.evaluate(r"""() => {
      const cats = [...document.querySelectorAll('#manual .mn-block .mn-cats .mn-cat')].map(c => ({
        head: c.querySelector('.mn-cat-head').innerText.replace(/\s+/g, ' ').trim(),
        rows: [...c.querySelectorAll('.mn-row')].map(r => r.querySelector('.mn-row-txt b').innerText.trim())
      }));
      const leadEl = document.querySelector('#manual .mn-block .mn-row-lead');
      const lead = leadEl ? leadEl.querySelector('.mn-row-txt b').innerText.trim() : null;
      const leadHref = leadEl ? leadEl.getAttribute('href') : null;
      const leadBg = leadEl ? getComputedStyle(leadEl).backgroundColor : '';
      const nSec3 = document.querySelectorAll('#manual .mn-block .mn-row-lead, #manual .mn-block .mn-cats .mn-row').length;
      const menuGroups = [...document.querySelectorAll('#moreMenu .more-group')].filter(g => g.querySelector('.more-title') && g.querySelectorAll('.more-item').length > 0).map(g => ({
        t: g.querySelector('.more-title').innerText.replace(/\s+/g, ' ').trim(),
        rows: [...g.querySelectorAll('.more-item')].map(r => {
          const b = r.querySelector('.mi-txt b').cloneNode(true);
          b.querySelectorAll('em').forEach(x => x.remove());
          return b.textContent.replace(/\s+/g, ' ').trim();
        })
      }));
      const visibleMenuRows = [...document.querySelectorAll('#moreMenu .more-item')]
        .filter(e => !e.closest('#morePwaGroup')).length;
      const s3 = document.querySelector('#manual .mn-block .mn-cats').parentElement;
      const s3t = s3.innerText;
      const fbRow = [...document.querySelectorAll('#manual .mn-block .mn-cats .mn-row')].find(e => /사용자 피드백/.test(e.innerText));
      const deepRow = [...document.querySelectorAll('#manual .mn-block .mn-cats .mn-row')].find(e => /딥스카이 확장/.test(e.innerText));
      return JSON.stringify({cats, lead, leadHref, leadBg, nSec3, menuGroups, visibleMenuRows,
        hasOldCookie: /하루 한 조각 우주 상식/.test(s3t), hasOldMerge: /딥스카이 · 별자리 문화/.test(s3t),
        fbOpen: fbRow ? fbRow.getAttribute('data-open') : null,
        deepHook: deepRow ? deepRow.hasAttribute('data-manual-more') : null,
        head: s3.querySelector('.mn-h').innerText.replace(/\s+/g, ' ').trim(),
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
    }"""))
    ok('B1 설명서 4묶음 머리글 = ☰ 더보기 4묶음 머리글', d['cats'] and
       [c['head'].replace('\ufe0f', '') for c in d['cats']] == [g['t'].replace('\ufe0f', '') for g in d['menuGroups']],
       {'mn': [c['head'] for c in d['cats']], 'menu': [g['t'] for g in d['menuGroups']]})
    ok('B2 묶음마다 줄 이름이 ☰ 더보기와 한 줄씩 같다 (3 · 2 · 4 · 4 = 13줄)',
       [c['rows'] for c in d['cats']] == [g['rows'] for g in d['menuGroups']]
       and [c['rows'] for c in d['cats']] == ROWS, [c['rows'] for c in d['cats']])
    ok('B3 리드 줄 포함 14줄 = ☰ 더보기 보이는 줄 14줄 (4묶음 · 14줄)',
       d['nSec3'] == 14 and d['visibleMenuRows'] == 14 and '14줄' in d['head'],
       {'sec3': d['nSec3'], 'menu': d['visibleMenuRows'], 'head': d['head']})
    ok('B4 맨 위 「📘 패럴랙스 사용 설명서」 리드 줄 (#manual · 금빛 바탕)',
       d['lead'] == '패럴랙스 사용 설명서' and d['leadHref'] == '#manual'
       and d['leadBg'] not in ('rgba(0, 0, 0, 0)', 'transparent'), {'lead': d['lead'], 'bg': d['leadBg']})
    ok('B5 메뉴에 없는 「우주 쿠키」 · 뭉친 스위치 줄 없음 · 「사용자 피드백」 줄은 data-open=feedback · 딥스카이 확장은 더보기 메뉴 열기',
       not d['hasOldCookie'] and not d['hasOldMerge'] and d['fbOpen'] == 'feedback' and d['deepHook'] is True,
       {'fb': d['fbOpen'], 'deep': d['deepHook']})
    ok('B6 390 넘침 0', d['over'] == 0, d['over'])
    ok('B7 설명서 390 콘솔 오류 0', errs == [], errs[:2])

    # B8 — 「사용자 피드백」 줄을 누르면 그 자리에서 의견함이 열린다
    pg.evaluate("() => { const b=[...document.querySelectorAll('#manual .mn-block .mn-cats .mn-row')].find(e=>/사용자 피드백/.test(e.innerText)); if (b) b.click(); }")
    pg.wait_for_timeout(700)
    fb = json.loads(pg.evaluate(r"""() => { const d = document.getElementById('feedbackDrawer');
      return JSON.stringify({hidden: d ? d.hidden : null, ctx: document.getElementById('fbContext') ? document.getElementById('fbContext').value : ''}); }"""))
    ok('B8 설명서 「사용자 피드백」 줄 → 의견함이 열리고 「참고할 상황」 = 「사용 설명서 화면」',
       fb['hidden'] is False and fb['ctx'] == '사용 설명서 화면', fb)
    pg.evaluate("() => { try { window.Feedback.close(true); } catch (e) {} }")
    pg.wait_for_timeout(400)

    # B9 — 「딥스카이 확장」 줄을 누르면 ☰ 더보기 메뉴가 열린다
    pg.evaluate("() => { const b=[...document.querySelectorAll('#manual .mn-block .mn-cats .mn-row')].find(e=>/딥스카이 확장/.test(e.innerText)); if (b) b.click(); }")
    pg.wait_for_timeout(600)
    mh = pg.evaluate("() => document.getElementById('moreMenu').hidden")
    ok('B9 설명서 「딥스카이 확장」 줄 → ☰ 더보기 메뉴 열림', mh is False, mh)
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(300)
    errs.clear()
    ctx.close()

    # ---------------- B10–B13 누름(:active) 실측 — v3.184 의 눈금으로 답한다
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')
    F = Force(ctx, pg)
    dbtn = F.diff_expr("([...document.querySelectorAll('#manual .mn-block .mn-cats button.mn-row')].find(e => /딥스카이 확장/.test(e.innerText)))", 'active')
    ok('B10 설명서 「열기」 버튼 줄(button.mn-row) — 누르면 scale .955 · opacity .78 (앵커 줄과 같은 눈금)',
       dbtn.get('tr') == ('none', 'matrix(0.955, 0, 0, 0.955, 0, 0)') and dbtn.get('op') == ('1', '0.78'), dbtn)
    dfa = F.diff_expr("document.querySelector('#manual .mn-block .mn-cats a.mn-row')", 'active')
    ok('B11 앵커 줄(a.mn-row)은 그대로 .955 · .78 (앵커와 버튼이 같은 눌림)', dfa.get('op') == ('1', '0.78'), dfa)
    ctx.close()

    # lf-tick (관측 로그 1~5 눈금)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')
    F = Force(ctx, pg)
    base_tr = json.loads(pg.evaluate(STYLE_EXPR % "document.querySelector('#plan .lf-tick')"))['tr']
    dt = F.diff_expr("document.querySelector('#plan .lf-tick')", 'active')
    ok('B12 관측 로그 1~5 눈금(button.lf-tick) — 누르면 translateX(-50%) 를 지킨 채 scale .88 · opacity .8',
       dt.get('tr') == (base_tr, 'matrix(0.88, 0, 0, 0.88, -12, 0)') or
       (dt.get('tr') and '0.88' in dt['tr'][1] and 'matrix' in dt['tr'][1]) and dt.get('op') == ('1', '0.8'),
       {'base': base_tr, 'diff': dt})
    ctx.close()

    # kr-pt (지도 지역 마커)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')
    F = Force(ctx, pg)
    dg = F.diff_expr("document.querySelector('#krMap g.kr-reg')", 'active')
    ok('B13 지도 지역 마커(g.kr-reg) — 누르면 opacity .72', dg.get('op') == ('1', '0.72'), dg)
    dgs = F.diff_expr("document.querySelector('#krMap g.kr-site')", 'active')
    ok('B14 지도 명소 마커(g.kr-site) — 누르면 opacity .72', dgs.get('op') == ('1', '0.72'), dgs)
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- C. 폰 누름 전수 (20화면)
def part_press_all(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')
    F = Force(ctx, pg)
    noact = []
    total = 0
    for st in STATES:
        pg.evaluate("(s) => { location.hash = '#' + s; }", st)
        pg.wait_for_timeout(650)
        rows = json.loads(pg.evaluate(LIST))
        for i, r in enumerate(rows):
            total += 1
            expr = ("(function(){ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden);"
                    "const v=vis[0]; if(!v) return null; const all=[];"
                    "vis.forEach(x=>{ if (x.closest('[hidden]')) return; x.querySelectorAll('button,a,[role=button],summary').forEach(e=>{"
                    " if(e.closest('[hidden]')) return; if(e.closest('details:not([open])') && e.tagName!=='SUMMARY' && !e.closest('summary')) return;"
                    " const rr=e.getBoundingClientRect(); if(rr.width<6||rr.height<6) return; const cs=getComputedStyle(e);"
                    " if(cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0) return; all.push(e); }); });"
                    "return all[%d] || null; })()" % i)
            df = F.diff_expr(expr, 'active')
            if not df:
                noact.append({'st': st, 'tag': r['tag'], 'cls': r['cls'][:30], 'name': r['name'][:20]})
    ok('C1 폰 누름 전수 — 20화면 %d개 조작 가운데 :active 반응 없음 0' % total,
       total > 1000 and not noact and errs == [], {'total': total, 'noactive': noact[:6], 'errs': errs[:2]})
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- D. 데스크톱 hover
def part_hover(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#sites', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')
    F = Force(ctx, pg)

    def halo():
        return json.loads(pg.evaluate("() => { const e=document.querySelector('#krMap .kr-pt .kr-halo'); const cs=getComputedStyle(e); return JSON.stringify({f: cs.fill, s: cs.stroke}); }"))
    b = halo()
    F.set("document.querySelector('#krMap .kr-pt')", 'hover')
    a = halo()
    F.set("document.querySelector('#krMap .kr-pt')", '')
    ok('D1 데스크톱 — 지도 마커에 가리키면 둘레(halo)가 밝아진다', b['f'] != a['f'] and a['f'] != 'rgba(0, 0, 0, 0)',
       {'before': b, 'after': a})
    pg.evaluate("() => location.hash = '#manual'")
    pg.wait_for_timeout(800)
    dm = F.diff_expr("document.querySelector('#manual .mn-block .mn-cats a.mn-row')", 'hover')
    ok('D2 데스크톱 — 설명서 줄 hover 바탕 (그대로)', bool(dm.get('bg')), dm)
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- E. 폭별 전수
PROBE = r"""() => {
  const de = document.documentElement;
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const brokenLocal = [...vis].reduce((a, s) => a + [...s.querySelectorAll('img')]
    .filter(i => i.complete && i.naturalWidth === 0 && !/^https?:/.test(i.getAttribute('src') || '')).length, 0);
  return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), imgs: brokenLocal});
}"""


def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        bad = []
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(600)
            d = json.loads(pg.evaluate(PROBE))
            if d['over'] or d['imgs']:
                bad.append({'st': st, **d})
        ok('E %dx%d 20화면 넘침 0 · 깨진 같은 출처 그림 0' % (w, h), not bad and errs == [],
           {'bad': bad[:2], 'errs': errs[:2]})
        errs.clear()
        ctx.close()


def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:200])
    return not fails


def main():
    part_source()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = None, (BASE or None)
        if not REMOTE:
            srv, base = T.local_server()
        try:
            part_390(br, base)
            part_press_all(br, base)
            part_hover(br, base)
            part_widths(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

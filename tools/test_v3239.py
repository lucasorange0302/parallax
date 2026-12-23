#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.238 → v3.240 — 「♿ 공지 카드 중첩 조작 요소 정리 — <article role="button"> → 제목이 진짜 버튼(.nt-open), 카드 전체 덮기(::after) · axe aria-allowed-role 420→0 · nested-interactive 344→0(노드 784→20) · ✍ 안내 문구 28차 다듬기(10줄 986 → 927자, 6.0%↓) · 📅 확인일 2026.12.23 · Supabase 0/0/0」

  16시 회차(2026-12-23). 20화면 × 5기기 스윕은 수정 전 v3.238 실서버에서 넘침 0 · 콘솔 0 ·
  11px 미만 글자 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 2(숨은 라이브 section-head 계측 한계) ·
  글자 겹침 23(인라인 <b> 줄 상자 계측 한계) · 키보드 초점 누락 0 · 44px 미만 누름 표적 0(접힌 details 안 「원리」 링크 1건) ·
  깨진 그림 0(외부 뉴스 이미지 .nc-img onerror 숨김 제외).

  이번 회차:
    ① ♿ 공지 카드(.nt-card) <article role="button" tabindex="0" aria-expanded> → role·tabindex·aria-expanded 제거,
       제목이 진짜 <button class="nt-open"> (aria-expanded·aria-controls) 이며 ::after 로 카드 전체를 덮습니다.
       「자세히」(.nt-more)는 position:relative z-index:1 로 그 위에. 초점 테두리는 .nt-card:has(.nt-open:focus-visible).
       axe 위반 노드 784 → 20(meta-viewport 20 고정), 공지사항 390·1280 두 판 위반 0.
    ② ✍ 안내 문구 28차 — 10줄 986 → 927자(6.0%↓).
    ③ 📅 관측 명소 34곳 URL · 확인일 2026.12.23 · 게시판 0/0/0.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3239.py
  실서버: python3 tools/test_v3239.py https://parallax-kr.vercel.app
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
AXE_PATH = pathlib.Path('/workspace/tools-out/axe.min.js')
RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

# v3.240 안내 문구 28차 — (파일, 옛 문구, 새 문구)
NEW28 = [
    ('index.html', '왼쪽이 달이 뜨는 시각(월출), 오른쪽이 지는 시각(월몰)입니다. 그 밤에 달이 없으면 다음 월출 시각을 적습니다.',
     '왼쪽이 뜨는 시각(월출), 오른쪽이 지는 시각(월몰). 그 밤에 달이 없으면 다음 월출 시각을 적습니다.'),
    ('index.html', '관측 지수와 같은 기준의 구름·강수입니다 — 시각을 고르지 않았을 때는 그 밤(어두운 시간) 평균, 시각을 고르면 그 시각 한 시간입니다. (Open-Meteo)',
     '관측 지수와 같은 기준의 구름·강수입니다 — 시각을 고르지 않았을 때는 그 밤(어두운 시간) 평균, 시각을 고르면 그 시각 한 시간. (Open-Meteo)'),
    ('index.html', '관측지 하늘의 어두움을 1(가장 어두움)~9(도심)로 나눈 국제적 기준. 낮을수록 은하수와 흐린 은하까지 보입니다.',
     '관측지 하늘 어두움을 1(가장 어두움)~9(도심)로 나눈 국제 기준. 낮을수록 은하수와 흐린 은하까지 보입니다.'),
    ('index.html', '행성 위치는 사이트 내 VSOP87 계열 근사 계산(Schlyter)으로, 실제와 ±1~2′ 차이가 날 수 있습니다.',
     '행성 위치는 사이트 내 VSOP87 근사 계산(Schlyter)으로 실제와 ±1~2′ 차이가 날 수 있습니다.'),
    ('sat.js', '위성은 초속 7~8km 로 지나가 4~6분이면 사라집니다. 가장 밝은 순간은 최대 고도 무렵입니다. TLE 오차로 ±1분 어긋날 수 있으니 1~2분 일찍 나가 하늘을 훑어보세요.',
     '위성은 초속 7~8km로 4~6분이면 사라집니다. 가장 밝은 순간은 최대 고도 무렵. TLE 오차로 ±1분 어긋날 수 있으니 1~2분 일찍 나가 하늘을 훑어보세요.'),
    ('sat.js', '위성 궤도 데이터를 불러오지 못했습니다. 인터넷이 없으면 내장 TLE 로도 동작하니, 잠시 뒤 다시 눌러 주세요.',
     '위성 궤도 데이터를 불러오지 못했습니다. 인터넷이 없어도 내장 TLE로 동작하니, 잠시 뒤 다시 눌러 주세요.'),
    ('lab-sims.js', '태양(1 M☉)의 주계열 수명을 약 100억 년(10 Gyr)으로 두면 <b>수명 ≈ 10 Gyr × (질량)^−2.5</b>입니다. 질량이 10배면 연료는 10배지만 밝기는 3,000배가 넘어 수명은 1/300로 줄어듭니다. 그래서 파란 별은 짧게 살고, 빨간 왜성은 우주 나이보다 오래 삽니다.',
     '태양(1 M☉)의 주계열 수명 약 100억 년(10 Gyr)을 기준으로 <b>수명 ≈ 10 Gyr × (질량)^−2.5</b>. 질량이 10배면 연료는 10배지만 밝기는 3,000배가 넘어 수명은 1/300로 줄어듭니다. 파란 별은 짧게 살고, 빨간 왜성은 우주 나이보다 오래 삽니다.'),
    ('lab-sims.js', '수치는 교과서 근사식으로 계산한 <b>경향</b>입니다(별: L≈M³·⁵, 수명≈10 Gyr·M⁻²·⁵ / 궤도: 케플러 법칙 / 적색편이: 특수상대론 + 허블 법칙). 실제 천체의 정밀 값은 질량·금속함량·회전에 따라 달라집니다.',
     '수치는 교과서 근사식의 <b>경향</b>입니다(별: L≈M³·⁵, 수명≈10 Gyr·M⁻²·⁵ / 궤도: 케플러 법칙 / 적색편이: 특수상대론 + 허블 법칙). 실제 값은 질량·금속함량·회전에 따라 다릅니다.'),
    ('space-ui.js', '이 사이트의 <strong>오늘 밤 하늘 정보</strong>(관측지·시각·달·행성·도감)를 알고 답하고, AI 답변은 <strong>하루 15회까지 무료</strong>입니다. 무료 AI 제공자(Pollinations)가 요청을 거절(HTTP 429)하면 내장 도우미가 대신 답하고, 다시 되는 시각은 남은 초로 알려 드립니다. ⚙️에서 Gemini·OpenAI 키를 넣으면 더 자유로운 질문도 가능합니다.<br>',
     '이 사이트의 <strong>오늘 밤 하늘 정보</strong>(관측지·시각·달·행성·도감)를 알고 답합니다. AI 답변은 <strong>하루 15회까지 무료</strong>. 무료 AI 제공자(Pollinations)가 거절(HTTP 429)하면 내장 도우미가 대신 답하고, 다시 되는 시각은 남은 초로 알려 드립니다. ⚙️에서 Gemini·OpenAI 키를 넣으면 더 자유로운 질문도 됩니다.<br>'),
    ('feedback.js', '불편한 점이나 있었으면 하는 기능을 알려 주세요. 지금 보고 있는 화면이 함께 전달되어 더 정확히 살펴볼 수 있습니다.',
     '불편한 점이나 있었으면 하는 기능을 알려 주세요. 지금 화면이 함께 전달되어 더 정확히 살펴볼 수 있습니다.'),
]
COPY_OLD28 = 986
COPY_NEW28 = 927
KEEP28 = ['7~8km', '4~6분', '±1분', '1~2분', '내장 TLE', '1 M☉', '100억 년', '10 Gyr', '10 Gyr × (질량)^−2.5', '3,000배', '1/300',
          'L≈M³·⁵', '수명≈10 Gyr·M⁻²·⁵', '케플러 법칙', '허블 법칙', '하루 15회', 'HTTP 429', 'Gemini·OpenAI',
          '1(가장 어두움)~9(도심)', '(Open-Meteo)', 'VSOP87', '±1~2′', '월출', '월몰']

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    lm = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    nt = (ROOT / 'notices.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.240 (APP_PATCH 149 · RELEASE 39)',
       "const APP_PATCH = '150'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-23.5', "var VERSION = '2026-12-23.6'" in sw)
    ok('A3 notices.js — 카드 article role/tabindex/aria-expanded 제거 · 제목이 <button class="nt-open"> (aria-expanded·aria-controls) · 카드 keydown 제거 · 초점 복원은 .nt-open',
       '<button class="nt-open" type="button" aria-expanded="\' + open + \'" aria-controls="\' + ptsId + \'">\' + esc(it.title) + \'</button></h3>\'' in nt
       and '\'" data-i="\' + i + \'">\' +' in nt
       and 'aria-expanded="\' + open + \'" aria-controls="\' + ptsId + \'"\'>\' +\n      \'<div class="nt-card-head">' not in nt
       and "card.setAttribute('role', 'button');" not in nt
       and "card.setAttribute('tabindex', '0');" not in nt
       and "card.addEventListener('keydown'" not in nt
       and "if (target === again) target = again.querySelector('.nt-open') || again;   // v3.239 — 카드 대신 제목 버튼" in nt, '')
    ok('A4 styles.css v3.240 블록 — .nt-card relative · .nt-open 리셋 · ::after inset 0 · .nt-more z-index 1 · :has(:focus-visible) 카드 테두리 · 끝 블록 그대로',
       '.nt-card { position: relative; }' in css
       and '.nt-open {\n  appearance: none; -webkit-appearance: none; background: none; border: 0;' in css
       and ".nt-open::after { content: ''; position: absolute; inset: 0; }" in css
       and '.nt-card .nt-more { position: relative; z-index: 1; }' in css
       and '.nt-card:has(.nt-open:focus-visible) { outline: 2px solid var(--accent-2); outline-offset: 2px; }' in css
       and css.rstrip().endswith('.score-basis { margin-left: -8px; margin-right: -8px; }')
       and lm.rstrip().endswith('html[data-layout="mobile"] .live-field input[type="range"] { height: 44px; margin: -7px 0; }'), '')
    miss_new, old_hit = [], []
    srcs = {}
    for fn, old, new in NEW28:
        src = srcs.setdefault(fn, (ROOT / fn).read_text(encoding='utf-8'))
        if new not in src:
            miss_new.append((fn, new[:24]))
        if old in src:
            old_hit.append((fn, old[:24]))
    ok('A5 안내 문구 28차 — 10줄 새 문장 소스 반영 · 옛 문구 10개 사라짐',
       not miss_new and not old_hit, {'miss': miss_new[:3], 'old': old_hit[:3]})
    oldsum = sum(len(re.sub(r'<[^>]+>', '', o)) for _, o, _ in NEW28)
    newsum = sum(len(re.sub(r'<[^>]+>', '', n)) for _, _, n in NEW28)
    ok('A6 안내 문구 28차 — 글자 수 986 → 927자(6.0%↓)',
       oldsum == COPY_OLD28 and newsum == COPY_NEW28, [oldsum, newsum])
    allsrc = '\n'.join((ROOT / f).read_text(encoding='utf-8') for f in ('index.html', 'sat.js', 'lab-sims.js', 'space-ui.js', 'feedback.js'))
    ok('A7 숫자·조건 보존 — ' + ' · '.join(KEEP28[:8]),
       all(x in allsrc for x in KEEP28), [x for x in KEEP28 if x not in allsrc])
    ok('A8 README 첫 절이 2026-12-23 16시 v3.240',
       readme.lstrip().startswith('## 2026-12-23 18시 대규모 업데이트 (44.92)') and '「v3.240」' in readme[:9000]
       and '## 2026-12-23 14시 대규모 업데이트 (44.90)' in readme, readme[:70])
    ok('A9 data-notices.js — v3.240 · 공지 211개 · 2026-12-23 생성 · 44.92',
       ntc.count('"v": "3.239"') == 1 and ntc.count('"v": "3.238"') == 1
       and re.search(r'생성 2026-12-23 · 212개', ntc) is not None and ntc.count('"i": ') == 212
       and '"n": "44.92"' in ntc, ntc.count('"i": '))
    labels = []
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        labels.append('>PARALLAX v3.240</p>' in html)
    ok('A10 네 판 표기 v3.240', all(labels), labels)
    ok('A11 단일 파일판 — nt-open · v3.240 CSS · 28차 문구 · APP_PATCH 149 · 판 v3.240',
       '<button class="nt-open" type="button" aria-expanded="' in single
       and '.nt-card:has(.nt-open:focus-visible) { outline: 2px solid var(--accent-2); outline-offset: 2px; }' in single
       and '수치는 교과서 근사식의 <b>경향</b>입니다' in single and '위성은 초속 7~8km로 4~6분이면 사라집니다.' in single
       and '왼쪽이 뜨는 시각(월출), 오른쪽이 지는 시각(월몰).' in single
       and "APP_PATCH = '150'" in single and '>PARALLAX v3.240</p>' in single, '')
    ok('A12 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))


# ---------------------------------------------------------------- B. 실화면 — 공지 카드 구조·조작
def part_cards(br, base):
    # B1 390 공지 — 카드 role/tabindex 0 · .nt-open = 카드 수 · 카드 가운데(아래쪽) 클릭 → BUTTON.nt-open 이 맞고 펼침 · aria 연결
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    s = J(pg.evaluate("""()=>{ const cs=[...document.querySelectorAll('#ntList .nt-card')]; const c=cs[0]; const b=c.querySelector('.nt-open');
      const r=c.getBoundingClientRect(); const x=r.left+r.width/2, y=r.bottom-8; const el=document.elementFromPoint(x,y);
      const pts=c.querySelector('.nt-pts'); let ph=''; if(pts){ const pr=pts.getBoundingClientRect(); const pe=document.elementFromPoint(pr.left+pr.width/2, pr.top+pr.height/2); ph=pe?pe.tagName+'.'+pe.className:''; }
      return JSON.stringify({n:cs.length, roles:cs.filter(x=>x.getAttribute('role')).length, tabs:cs.filter(x=>x.getAttribute('tabindex')!==null).length,
        opens:document.querySelectorAll('#ntList .nt-open').length, titles:document.querySelectorAll('#ntList .nt-title').length,
        btag:b&&b.tagName, exp:b&&b.getAttribute('aria-expanded'), ctrl:b&&b.getAttribute('aria-controls'), ulId:pts?pts.id:null,
        cardExp:c.getAttribute('aria-expanded'), cardCtrl:c.getAttribute('aria-controls'), hit: el?el.tagName+'.'+el.className:'', ptsHit: ph,
        mo: c.querySelectorAll('.nt-more').length}); }"""))
    pos = J(pg.evaluate("()=>{ const c=document.querySelector('#ntList .nt-card'); c.scrollIntoView({block:'center', behavior:'instant'}); const r=c.getBoundingClientRect(); return JSON.stringify({x:r.left+r.width/2, y:r.bottom-8}); }"))
    pg.mouse.click(pos['x'], pos['y']); pg.wait_for_timeout(420)
    opened = pg.evaluate("()=>{ const c=document.querySelector('#ntList .nt-card'); return {open:c.classList.contains('is-open'), exp:(c.querySelector('.nt-open')||{}).getAttribute('aria-expanded'), li:c.querySelectorAll('.nt-pts li').length}; }")
    ok('B1 390 공지 — 카드 role 0·tabindex 0·aria-expanded 없음 · .nt-open = 카드 수(제목 버튼) · 카드 클릭 → BUTTON.nt-open 이 받아 펼침 · aria-controls = ntPts-0',
       s['n'] >= 200 and s['roles'] == 0 and s['tabs'] == 0 and s['opens'] == s['n'] and s['titles'] == s['n']
       and s['btag'] == 'BUTTON' and s['exp'] == 'false' and s['ctrl'] == s['ulId'] == 'ntPts-0'
       and s['cardExp'] is None and s['cardCtrl'] is None
       and s['hit'] == 'BUTTON.nt-open' and s['ptsHit'] == 'BUTTON.nt-open'
       and opened['open'] and opened['exp'] == 'true' and opened['li'] == 4
       and pg.evaluate(OVER) == 0 and not errs,
       {'s': s, 'opened': opened, 'errs': errs[:1]})
    ctx.close()

    # B2 390 공지 — 제목 버튼 Enter 펼침·초점 유지 · 다시 Enter 접힘·초점 유지 · 한 번에 하나만
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>document.querySelector('#ntList .nt-card .nt-open').focus()")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    a1 = pg.evaluate("()=>{ const a=document.activeElement; const c=document.querySelector('#ntList .nt-card'); return {tag:a.tagName, cls:String(a.className||''), inCard:!!(a.closest&&a.closest('.nt-card')), open:c.classList.contains('is-open'), exp:c.querySelector('.nt-open').getAttribute('aria-expanded'), li:c.querySelectorAll('.nt-pts li').length}; }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    a2 = pg.evaluate("()=>{ const a=document.activeElement; const c=document.querySelector('#ntList .nt-card'); return {tag:a.tagName, cls:String(a.className||''), inCard:!!(a.closest&&a.closest('.nt-card')), open:c.classList.contains('is-open'), exp:c.querySelector('.nt-open').getAttribute('aria-expanded')}; }")
    ok('B2 390 공지 제목 버튼(.nt-open) — Enter 펼침(요점 4줄) + 초점 같은 버튼 유지 · 다시 Enter 접힘 + 초점 유지',
       a1['tag'] == 'BUTTON' and 'nt-open' in a1['cls'] and a1['inCard'] and a1['open'] and a1['exp'] == 'true' and a1['li'] == 4
       and a2['tag'] == 'BUTTON' and 'nt-open' in a2['cls'] and a2['inCard'] and (not a2['open']) and a2['exp'] == 'false'
       and not errs, {'open': a1, 'closed': a2, 'errs': errs[:1]})
    ctx.close()

    # B3 390 공지 — .nt-more 이 ::after 위(z-index 1)에서 맞음 · 클릭·Enter 펼침/접힘 + 초점 같은 버튼 유지 · 44px
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    m0 = J(pg.evaluate("""()=>{ const c=[...document.querySelectorAll('#ntList .nt-card')].find(x=>x.querySelector('.nt-more')); const m=c.querySelector('.nt-more');
      m.scrollIntoView({block:'center', behavior:'instant'}); const r=m.getBoundingClientRect();
      const el=document.elementFromPoint(r.left+r.width/2, r.top+r.height/2);
      return JSON.stringify({hit: el?el.tagName+'.'+el.className:'', hitSelf: !!el && (el===m || m.contains(el)), h: Math.round(r.height), txt:m.innerText.trim()}); }"""))
    pg.evaluate("()=>{ const c=[...document.querySelectorAll('#ntList .nt-card')].find(x=>x.querySelector('.nt-more')); c.querySelector('.nt-more').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    b1 = pg.evaluate("()=>{ const a=document.activeElement; const c=[...document.querySelectorAll('#ntList .nt-card')].find(x=>x.querySelector('.nt-more')); return {tag:a.tagName, cls:String(a.className||''), inMore:!!(a.closest&&a.closest('.nt-more')), open:c.classList.contains('is-open'), exp:c.querySelector('.nt-more').getAttribute('aria-expanded'), txt:c.querySelector('.nt-more').innerText.trim(), openBtnExp:c.querySelector('.nt-open').getAttribute('aria-expanded')}; }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    b2 = pg.evaluate("()=>{ const a=document.activeElement; const c=[...document.querySelectorAll('#ntList .nt-card')].find(x=>x.querySelector('.nt-more')); return {tag:a.tagName, inMore:!!(a.closest&&a.closest('.nt-more')), open:c.classList.contains('is-open'), txt:c.querySelector('.nt-more').innerText.trim()}; }")
    ok('B3 390 공지 「자세히」(.nt-more) — ::after 위(z-index 1)에서 맞음 · 높이 44px · Enter 펼침(접기)·접힘 + 초점 같은 버튼 유지',
       m0['hitSelf'] and m0['hit'] == 'BUTTON.nt-more' and m0['h'] >= 44
       and b1['tag'] == 'BUTTON' and b1['inMore'] and b1['open'] and b1['exp'] == 'true' and b1['txt'] == '접기'
       and b1['openBtnExp'] == 'true' and b2['inMore'] and (not b2['open']) and b2['txt'].startswith('자세히')
       and not errs, {'m0': m0, 'open': b1, 'closed': b2, 'errs': errs[:1]})
    ctx.close()

    # B4 1280 공지 — 5기기 아님(1280) · 카드 role 0 · .nt-open = 카드 수 · 둘째 카드 클릭 시 첫 카드 접힘(하나만) · 넘침 0
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#notices', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    d0 = J(pg.evaluate("""()=>{ const cs=[...document.querySelectorAll('#ntList .nt-card')];
      return JSON.stringify({n:cs.length, roles:cs.filter(x=>x.getAttribute('role')).length, tabs:cs.filter(x=>x.getAttribute('tabindex')!==null).length,
        opens:document.querySelectorAll('#ntList .nt-open').length, titles:document.querySelectorAll('#ntList .nt-title').length}); }"""))
    pg.evaluate("()=>{ document.querySelectorAll('#ntList .nt-card')[0].scrollIntoView({block:'start', behavior:'instant'}); }")
    pg.wait_for_timeout(250)
    for idx in (0, 1):
        p = J(pg.evaluate("(i)=>{ const c=document.querySelectorAll('#ntList .nt-card')[i]; const r=c.getBoundingClientRect(); const x=r.left+r.width/2, y=r.top+r.height/2; const el=document.elementFromPoint(x,y); return JSON.stringify({x, y, hit: el?el.tagName+'.'+el.className:''}); }", idx))
        pg.mouse.click(p['x'], p['y']); pg.wait_for_timeout(420)
    st = pg.evaluate("()=>{ const cs=[...document.querySelectorAll('#ntList .nt-card')]; return {open:cs.map((c,i)=>c.classList.contains('is-open')?i:-1).filter(i=>i>=0)}; }")
    ok('B4 1280 공지 — 카드 role 0·tabindex 0 · .nt-open = 카드 수 · 카드 가운데 클릭 → BUTTON.nt-open · 하나만 펼침(둘째 클릭 시 첫 카드 접힘) · 넘침 0',
       d0['n'] >= 200 and d0['roles'] == 0 and d0['tabs'] == 0 and d0['opens'] == d0['n'] and d0['titles'] == d0['n']
       and p['hit'] == 'BUTTON.nt-open' and st['open'] == [1]
       and pg.evaluate(OVER) == 0 and not errs, {'d0': d0, 'hit': p['hit'], 'open': st, 'errs': errs[:1]})
    ctx.close()

    # B5 axe-core — 390·1280 공지사항: 390 은 meta-viewport 뿐 · 1280 은 위반 0 (v3.238: aria-allowed-role 210 · nested-interactive 172)
    if AXE_PATH.exists():
        axe = AXE_PATH.read_text(encoding='utf-8')
        res = {}
        for tag, page, w, h, mob in [('notices390', 'mobile.html', 390, 844, True), ('notices1280', 'desktop.html', 1280, 800, False)]:
            ctx, pg, errs = T.open_page(br, base, page, '#notices', viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1800)
            pg.add_script_tag(content=axe)
            r = J(pg.evaluate("""async () => { const r = await axe.run(document, {resultTypes:['violations']});
              return JSON.stringify(r.violations.map(v => ({id:v.id, n:v.nodes.length}))); }"""))
            res[tag] = r
            ctx.close()
        ok('B5 axe-core — 390 공지사항은 meta-viewport 1 뿐 · 1280 공지사항은 위반 0 (aria-allowed-role 0 · nested-interactive 0)',
           res.get('notices390') == [{'id': 'meta-viewport', 'n': 1}] and res.get('notices1280') == [], res)
    else:
        ok('B5 axe-core — 도구 없음(건너뜀)', False, str(AXE_PATH))

    # B6 390 공지 — 키보드 Tab 으로 제목 버튼에 닿으면 카드 둘레 초점 테두리(:has(:focus-visible) 2px) · :where 리셋으로 글자 모양 유지
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const q=document.getElementById('ntQuery'); if(q) q.focus(); window.scrollTo(0,0); }")
    reached = None
    for _ in range(14):
        pg.keyboard.press('Tab')
        info = J(pg.evaluate("""()=>{ const a=document.activeElement; if(!a || !a.classList || !a.classList.contains('nt-open')) return 'null';
          const c=a.closest('.nt-card'); const cs=getComputedStyle(c); const bs=getComputedStyle(a);
          return JSON.stringify({tag:a.tagName, outline: cs.outlineStyle+' '+cs.outlineWidth, has: c.matches(':has(.nt-open:focus-visible)'),
            fs: bs.fontSize, fw: bs.fontWeight, ta: bs.textAlign, color: bs.color, cardColor: getComputedStyle(c).color}); }"""))
        if info is not None:
            reached = info
            break
    ok('B6 390 공지 — Tab 으로 .nt-open 에 닿으면 카드 둘레 :has(:focus-visible) 2px 실선 테두리 · 버튼 글자 모양은 제목 그대로(왼쪽 정렬·굵게·색 유지)',
       reached and reached['has'] and reached['outline'] == 'solid 2px' and reached['ta'] == 'left'
       and reached['fw'] == '700' and reached['color'] == reached['cardColor']
       and not errs, {'reached': reached, 'errs': errs[:1]})
    ctx.close()


# ---------------------------------------------------------------- C. 오늘 밤 = 달력 22시
def part_today(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    t = {}
    for _ in range(16):
        t = J(pg.evaluate("""()=>{ const g=id=>(document.getElementById(id)||{}).innerText||'';
          return JSON.stringify({num:g('heroScoreNum').trim(), pct:g('heroMoonPct'), cloud:g('heroCloud'), dark:g('heroDarkHours')}); }"""))
        if re.search(r'달 없는 시간 (\d+)분', t.get('dark', '')) and re.search(r'(\d+)%', t.get('pct', '')):
            break
        pg.wait_for_timeout(500)
    pg.evaluate("()=>{ location.hash='#calendar'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1500)
    c = J(pg.evaluate("""()=>{ const cur=document.querySelector('.skc-day.is-today');
      return JSON.stringify({label:cur?cur.getAttribute('aria-label'):'', txt:cur?cur.innerText.replace(/\\s+/g,' '):''}); }"""))
    lab = c['label'] or ''
    mpct = re.search(r'(\d+)%', t['pct']).group(1) if re.search(r'(\d+)%', t.get('pct', '')) else '?'
    md = re.search(r'달 없는 시간 (\d+)분', t.get('dark', ''))
    if md:
        dark_lbl = '달 없는 시간 %s분' % md.group(1)
        dark_ok = dark_lbl in lab
    else:
        dark_lbl = '달 없는 시간 거의 없음'
        dark_ok = ('달이 밤새 떠 있음' in lab) or ('달 없는 시간' in lab)
    if '%' in t.get('cloud', '') and '예보 연결 실패' not in t['cloud']:
        cloud_word = t['cloud'].split('·')[-1].strip() if '·' in t['cloud'] else ''
        cloud_ok = ('구름 %s%%' % t['cloud'].split('%')[0]) in lab or (cloud_word and cloud_word in lab)
    else:
        cloud_ok = ('예보 연결 실패' in t.get('cloud', '')) and ('맑은 하늘 가정' in lab)
    ok('C1 「오늘 밤」 요약 카드 = 달력 오늘 칸(22시 기준) — 지수 %s점 · 달 %s%% · %s · 구름 %s' % (t.get('num'), mpct, dark_lbl, t.get('cloud')),
       ('관측 지수 %s점' % t.get('num')) in lab and ('달 %s%%' % mpct) in lab and dark_ok and cloud_ok and not errs,
       {'today': t, 'cal': lab[:160]})
    ctx.close()


# ---------------------------------------------------------------- D. 지켜진 것
LOW_HTML = r"""() => {
  const out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').trim(); if (!t) continue;
    const el = n.parentElement; if (!el) continue;
    if (el.closest('svg')) continue;
    if (el.closest('.ver-now')) continue;
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const fs = parseFloat(cs.fontSize);
    if (fs < 11.2) out.push({fs: Math.round(fs * 100) / 100, cls: String(el.className || el.tagName).slice(0, 24), t: t.slice(0, 14)});
  }
  return JSON.stringify(out.slice(0, 10));
}"""


def part_keep(br, base):
    issues = []
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in STATES:
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(520 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn', 'notices') else 920)
            ov = pg.evaluate(OVER)
            if ov or errs:
                issues.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('D1 20화면 × 390·1280 — 가로 넘침 0 · 콘솔 오류 0', not issues, issues[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    low = []
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(620 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 920)
        pg.evaluate("()=>{ const v=[...document.querySelectorAll('section[data-view]')].find(s=>!s.hidden); if(v) v.querySelectorAll('details').forEach(d=>d.open=true); }")
        pg.wait_for_timeout(180)
        r = J(pg.evaluate(LOW_HTML))
        if r:
            low.append({'st': st, 'n': len(r), 'ex': r[:2]})
    ok('D2 390 20화면(+details 열기) 11.2px 미만 HTML 글자 0개 (SVG 라벨·ver-now 제외)', not low, low[:3])
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    lv = J(pg.evaluate("""()=>{ const c=document.getElementById('liveDeepChip'); if(!c) return 'null';
      c.scrollIntoView({block:'center', behavior:'instant'}); const r=c.getBoundingClientRect(); const cx=r.left+r.width/2, cy=r.top+r.height/2;
      const hit=(dx,dy)=>{ const e=document.elementFromPoint(cx+dx, cy+dy); return !!e && (e===c || c.contains(e) || e.contains(c)); };
      const sc=document.getElementById('liveSensorChip').getBoundingClientRect();
      return JSON.stringify({w:Math.round(r.width), h:Math.round(r.height), hit:{l:hit(-19,0), r:hit(19,0), t:hit(0,-19), b:hit(0,19)},
        scH: Math.round(sc.height)}); }"""))
    ok('D3 390 라이브 딥스카이 칩 — 보이는 30px 그대로 · ±19px 4방향 유지 · 센서 칩 30px 그대로',
       lv and lv['h'] == 30 and all(lv['hit'].values()) and lv['scH'] == 30, lv)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    vn = J(pg.evaluate("""()=>{ const e=document.querySelector('.mv-chip .ver-now'); if(!e) return 'null';
      return JSON.stringify({fs: getComputedStyle(e).fontSize}); }"""))
    ok('D4 더보기 「현재」 알약 .ver-now 10.24px(.64rem) 그대로 — test_v3207 호환',
       vn and vn['fs'] == '10.24px', vn)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    tl = J(pg.evaluate("""()=>{ const bs=[...document.querySelectorAll('#tonightTargets .ti-open')];
      return JSON.stringify({n:bs.length, lbl:bs.filter(b=>(b.getAttribute('aria-label')||'').includes('상세 보기')).length,
        txt:bs.filter(b=>(b.innerText||'').trim().length>0).length, strongs:document.querySelectorAll('#tonightTargets .target-item strong').length}); }"""))
    ok('D5 390 오늘 밤 추천 카드 — .ti-open 모두 이름표 「… 상세 보기」 · 안에 <strong> 이름 유지(test_v3113 호환)',
       tl['n'] >= 8 and tl['lbl'] == tl['n'] and tl['txt'] == tl['n'] and tl['strongs'] == tl['n'], tl)
    ctx.close()

    # D6 390 공지 — .nt-more 높이 44px(v3.211 44px 터치) 그대로 · 카드 안 글자 겹침/넘침 없음
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    mm = J(pg.evaluate("""()=>{ const cs=[...document.querySelectorAll('#ntList .nt-card')].filter(x=>x.querySelector('.nt-more')).slice(0,12);
      const hs=cs.map(c=>Math.round(c.querySelector('.nt-more').getBoundingClientRect().height));
      const tn=document.querySelector('#ntList .nt-title .nt-open'); const tr=tn?tn.getBoundingClientRect():null;
      return JSON.stringify({heights:hs, minH:Math.min.apply(null,hs), titleW: tr?Math.round(tr.width):0, sw: tn?tn.scrollWidth:0, cw: tn?tn.clientWidth:0}); }"""))
    ok('D6 390 공지 「자세히」 높이 44px 그대로 · 제목 버튼이 카드 폭 안에 들어옴(넘침 0)',
       mm and mm['minH'] >= 44 and mm['titleW'] > 100 and mm['sw'] <= mm['cw'] + 2 and not errs, {'m': mm, 'errs': errs[:1]})
    ctx.close()


def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:260])
    return not fails


def main():
    part_a()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = None, (BASE or None)
        if not REMOTE:
            srv, base = T.local_server()
        try:
            part_cards(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

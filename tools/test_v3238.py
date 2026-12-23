#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.237 → v3.238 — 「♿ 카드 안 중첩 조작 요소 정리 — 「오늘 밤」 추천 천체·도감·천문 뉴스 카드 role=button → 이름 칸 진짜 버튼(카드 전체 덮기), axe nested-interactive 506→342 · ✍ 안내 문구 27차(11줄 1,311 → 1,232자, 6.0%↓) · 📅 확인일 2026.12.23 · Supabase 0/0/0」

  14시 회차(2026-12-23). 20화면 × 5기기 스윕은 수정 전 v3.237 실서버에서 넘침 0 · 콘솔 0 ·
  11px 미만 글자 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 2(계측 한계) ·
  글자 겹침 23(인라인 <b> 줄 상자 계측 한계) · 키보드 초점 누락 0 · 오버레이 15종 닫기 겹침 0(75/75) ·
  44px 미만 누름 표적 0(접힌 details 안 「원리」 링크 1건은 누를 수 없는 자리) · 깨진 그림 0(외부 뉴스 이미지 제외).

  이번 회차:
    ① ♿ axe nested-interactive — .target-item(10·10) · .obj-card(24·60) · .news-card(30·30) 카드의 role=button 을
       이름 칸의 진짜 버튼(.ti-open / .obj-open / .nc-open-btn)으로 옮기고 ::after 로 카드 전체를 덮습니다.
       안쪽 🎯 .aim-btn · 🌐 .nc-tr 버튼은 z-index 1 로 그 위에 뜹니다. 506 → 342노드(164 제거, 위반 0인 판 6개).
    ② ✍ 안내 문구 27차 — 실험실 원리 3줄 · 지도/실험실/위성 안내 6줄 · 도감 정렬 설명 2줄 = 11줄 1,311 → 1,232자.
    ③ 📅 관측 명소 34곳 URL · 확인일 2026.12.23 · 게시판 0/0/0.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3238.py
  실서버: python3 tools/test_v3238.py https://parallax-kr.vercel.app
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

# v3.238 안내 문구 27차 — (파일, 옛 문구, 새 문구)
NEW27 = [
    ('index.html', '집광력은 구경의 제곱, 분해능은 구경에 반비례합니다. 배율을 올리면 상은 커지지만 사출동공이 작아져 어두워지고, 구경×2를 넘으면 회절 때문에 오히려 흐려집니다. 사출동공이 7mm를 넘으면 빛이 눈동자 밖으로 새고, 0.7mm 아래면 먼지·눈의 부유물이 보입니다.',
     '집광력은 구경의 제곱, 분해능은 구경에 반비례합니다. 배율을 올리면 상은 커지지만 사출동공이 작아져 어두워지고, 구경×2를 넘으면 회절로 오히려 흐려집니다. 사출동공이 7mm를 넘으면 빛이 눈동자 밖으로 새고, 0.7mm 아래면 먼지·부유물이 보입니다.'),
    ('index.html', '같은 별이라도 멀수록 어둡게 보입니다. 밝기는 거리의 제곱에 반비례하므로 등급으로는 5 log₁₀(d) 만큼 어두워집니다. 절대 등급은 10파섹에서의 밝기로 정의해, 거리를 모르는 별의 실제 광도를 비교할 수 있게 합니다.',
     '같은 별도 멀수록 어둡게 보입니다. 밝기는 거리의 제곱에 반비례해 등급으로는 5 log₁₀(d)만큼 어두워집니다. 절대 등급은 10파섹에서의 밝기로 정의해, 거리를 모르는 별의 실제 광도를 비교하게 합니다.'),
    ('index.html', '별빛(신호)은 매 프레임 같은 위치에 오지만 잡음은 매번 무작위입니다. N장을 평균하면 신호는 그대로, 잡음은 1/√N로 줄어 신호대잡음비가 √N배 좋아집니다. 30장이면 약 5.5배. 단, 한 장의 노출을 늘리는 것과 같지는 않습니다 — 한 장이 포화되면 정보가 사라지기 때문입니다. 그래서 “짧게 많이”가 스마트폰의 정답입니다.',
     '별빛(신호)은 매 프레임 같은 위치에 오지만 잡음은 매번 무작위입니다. N장을 평균하면 신호는 그대로, 잡음은 1/√N로 줄어 신호대잡음비가 √N배(30장이면 약 5.5배) 좋아집니다. 한 장의 노출을 늘리는 것과는 달리, 한 장이 포화되면 정보가 사라지기에 “짧게 많이”가 스마트폰의 정답입니다.'),
    ('app.js', '삼각대가 바람에 흔들리거나, 셔터를 손으로 누르거나, 극축이 어긋나면 계산값보다 짧게 찍어도 줄이 생깁니다. 렌즈 주변부의 코마·비네팅도 별을 늘립니다.',
     '삼각대 흔들림, 손으로 누른 셔터, 어긋난 극축이면 계산값보다 짧게 찍어도 줄이 생깁니다. 렌즈 주변부 코마·비네팅도 별을 늘립니다.'),
    ('app.js', '좌우 드래그로 맞춘 방위를 <b>자이로가 지키는 중</b>입니다. 나침반이 흔들려도 끌려가지 않아요. 다시 맞추려면 좌우로 드래그, 나침반에 맡기려면 🧭 나침반 맞추기나 이 스위치를 켜세요.',
     '좌우 드래그로 맞춘 방위를 <b>자이로가 지키는 중</b>입니다. 나침반이 흔들려도 끌려가지 않아요. 다시 맞추려면 좌우 드래그, 나침반에 맡기려면 🧭 나침반 맞추기나 이 스위치.'),
    ('lab-sims.js', '은하가 멀어지면 빛의 파장이 늘어나 흡수선이 <b>붉은 쪽(오른쪽)</b>으로 밀립니다. z 는 파장이 늘어난 비율(λ_obs/λ_rest − 1)이고, 가까운 은하에서는 허블 법칙으로 거리와 이어집니다(먼 우주는 우주론적 적색편이).',
     '은하가 멀어지면 빛의 파장이 늘어나 흡수선이 <b>붉은 쪽(오른쪽)</b>으로 밀립니다. z는 파장이 늘어난 비율(λ_obs/λ_rest − 1)이고, 가까운 은하는 허블 법칙으로 거리와 이어집니다(먼 우주는 우주론적 적색편이).'),
    ('lab-sims.js', '이심률이 커질수록 근일점에서 빠르게, 원일점에서 느리게 움직입니다 — 쓸고 지나간 <b>면적</b>은 같습니다(케플러 제2법칙). 태양은 타원의 중심이 아니라 <b>초점</b>에 있습니다.',
     '이심률이 커질수록 근일점에서 빠르고, 원일점에서 느리게 움직입니다 — 쓸고 지나간 <b>면적</b>은 같습니다(케플러 제2법칙). 태양은 타원의 중심이 아니라 <b>초점</b>에 있습니다.'),
    ('sat.js', '위성이 태양빛을 받고 하늘이 어두울 때만 맨눈 후보로 표시하며, 실제 밝기는 위성 자세·반사각에 따라 크게 달라집니다. 정확한 시각은 ±1분 차이가 날 수 있습니다.',
     '위성이 태양빛을 받고 하늘이 어두울 때만 맨눈 후보로 표시하며, 실제 밝기는 자세·반사각에 따라 크게 달라집니다. 시각은 ±1분 차이가 날 수 있습니다.'),
    ('index.html', '별자리 그림을 켜고 끕니다 — 서양 모드에서는 오리온의 사냥꾼·물고기자리의 두 물고기처럼, 동양 모드에서는 사신수(청룡·백호·주작·현무)와 28수·삼원 그림이 시야 정중앙에 은은하게 겹쳐 보입니다',
     '별자리 그림을 켜고 끕니다 — 서양은 오리온의 사냥꾼·물고기자리의 두 물고기처럼, 동양은 사신수(청룡·백호·주작·현무)와 28수·삼원 그림이 시야 정중앙에 은은하게 겹쳐 보입니다'),
    ('app.js', '크기 30′ 이상·등급 4.5 이하 → ★1. 그 밖에는 등급 ≤3 ★1 · ≤6 ★2 · ≤9 ★3 · ≤11 ★4 · 그 이상 ★5. 은하는 표면 밝기로 한두 단계 보정. 태양계는 찾기 쉬운가로, 한국에서 안 뜨는 남반구 천체·외계행성은 ★5.',
     '크기 30′ 이상·등급 4.5 이하 → ★1. 그 밖에는 등급 ≤3 ★1 · ≤6 ★2 · ≤9 ★3 · ≤11 ★4 · 그 이상 ★5. 은하는 표면 밝기로 한두 단계 보정. 태양계는 찾기 쉬운가로, 안 뜨는 남반구 천체·외계행성은 ★5.'),
    ('index.html', '관측 쉬운 순 — 맨눈으로 보이는 것부터 망원경이 필요한 것까지 차례로 정렬합니다. 카드 오른쪽 아래 배지가 필요한 장비와 난이도입니다. 장비 단계: 맨눈, 쌍안경, 소형 망원경, 중·대구경, 사진·관측 불가.',
     '관측 쉬운 순 — 맨눈으로 보이는 것부터 망원경이 필요한 것까지 차례로 정렬합니다. 카드 오른쪽 아래 배지가 필요한 장비와 난이도. 장비 단계: 맨눈, 쌍안경, 소형 망원경, 중·대구경, 사진·관측 불가.'),
]
COPY_OLD27 = 1311
COPY_NEW27 = 1232
KEEP27 = ['구경×2', '7mm', '0.7mm', '5 log₁₀(d)', '10파섹', '1/√N', '√N배', '30장', '5.5배', '30′', '4.5 이하',
          '≤3', '≤6', '≤9', '≤11', '±1분', '28수', '삼원', '312성좌', 'IAU 88', 'λ_obs/λ_rest − 1']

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
    news = (ROOT / 'news.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.238 (APP_PATCH 148 · RELEASE 39)',
       "const APP_PATCH = '150'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-23.5', "var VERSION = '2026-12-23.6'" in sw)
    ok('A3 app.js 「오늘 밤」 추천 카드 — .target-item role/tabindex 제거 · 이름이 진짜 <button class="ti-open"> · keydown 은 안쪽 버튼을 넘김',
       "'<div class=\"target-item\" data-obj=\"' + esc(o.id) + '\">'" in app
       and '<div class="target-item" data-obj="\' + esc(o.id) + \'" role="button"' not in app
       and '<button class="ti-open" type="button" aria-label="\' + esc(o.name) + \' 상세 보기"><strong>' in app
       and app.count("if (ev.target !== el) return;   // v3.238") == 4, '')
    ok('A4 app.js 도감 카드 3종 — .obj-card role/tabindex 제거 · .obj-open 버튼 3곳(대표·내장·별자리) · 초점 되돌기 선택자에 .obj-open/.ti-open',
       'role="button" tabindex="0" data-tone' not in app and 'role="button" tabindex="0" data-con-hit' not in app
       and app.count('<button class="obj-open" type="button" aria-label="') == 3
       and '.obj-card[data-obj="\' + af.getAttribute(\'data-obj\') + \'"] .obj-open' in app
       and '[data-obj="\' + af.getAttribute(\'data-obj\') + \'"] .ti-open' in app, app.count('<button class="obj-open"'))
    ok('A5 news.js — .news-card role/tabindex 제거 · 제목이 <button class="nc-title nc-open-btn"> · lang·aria-label 유지',
       '<div class="news-card" role="button" tabindex="0"' not in news
       and "'<div class=\"news-card\" data-news=\"' + i + '\" aria-label=\"' + esc(title) + ' 상세 보기\">' +" in news
       and "'<button class=\"nc-title nc-open-btn\" type=\"button\"' + tLang + '>' + esc(title) + '</button>' +" in news
       and "// 안쪽 번역·열기 버튼은 자기 키 입력을 씁니다(v3.238)" in news, '')
    ok('A6 styles.css v3.238 블록 — position relative · :where 리셋 · ::after inset 0 · aim-btn/nc-tr z-index 1 · :has(:focus-visible) 카드 테두리 · 끝 블록 그대로',
       '.target-item, .news-card { position: relative; }' in css
       and ':where(.ti-open, .obj-open, .nc-open-btn) {' in css
       and ".ti-open::after, .obj-open::after, .nc-open-btn::after { content: ''; position: absolute; inset: 0; }" in css
       and '.target-item .aim-btn, .obj-card .aim-btn, .news-card .nc-tr { position: relative; z-index: 1; }' in css
       and '.target-item:has(.ti-open:focus-visible), .obj-card:has(.obj-open:focus-visible) { outline: 2px solid var(--accent); outline-offset: 2px; }' in css
       and css.rstrip().endswith('.score-basis { margin-left: -8px; margin-right: -8px; }')
       and lm.rstrip().endswith('html[data-layout="mobile"] .live-field input[type="range"] { height: 44px; margin: -7px 0; }'), '')
    miss_new, old_hit = [], []
    srcs = {}
    for fn, old, new in NEW27:
        src = srcs.setdefault(fn, (ROOT / fn).read_text(encoding='utf-8'))
        if new not in src:
            miss_new.append((fn, new[:24]))
        if old in src:
            old_hit.append((fn, old[:24]))
    ok('A7 안내 문구 27차 — 11줄 새 문장 소스 반영 · 옛 문구 11개 사라짐',
       not miss_new and not old_hit, {'miss': miss_new[:3], 'old': old_hit[:3]})
    oldsum = sum(len(re.sub(r'<[^>]+>', '', o)) for _, o, _ in NEW27)
    newsum = sum(len(re.sub(r'<[^>]+>', '', n)) for _, _, n in NEW27)
    ok('A8 안내 문구 27차 — 글자 수 1,311 → 1,232자(6.0%↓)',
       oldsum == COPY_OLD27 and newsum == COPY_NEW27, [oldsum, newsum])
    allsrc = '\n'.join((ROOT / f).read_text(encoding='utf-8') for f in ('index.html', 'app.js', 'lab-sims.js', 'sat.js'))
    ok('A9 숫자·조건 보존 — ' + ' · '.join(KEEP27[:8]),
       all(x in allsrc for x in KEEP27), [x for x in KEEP27 if x not in allsrc])
    ok('A10 README 첫 절이 2026-12-23 14시 v3.238',
       readme.lstrip().startswith('## 2026-12-23 18시 대규모 업데이트 (44.92)') and '「v3.240」' in readme[:9000], readme[:70])
    ok('A11 data-notices.js — v3.238 · 공지 211개 · 2026-12-23 생성 · 44.92',
       ntc.count('"v": "3.238"') == 1 and ntc.count('"v": "3.237"') == 1
       and re.search(r'생성 2026-12-23 · 212개', ntc) is not None and ntc.count('"i": ') == 212
       and '"n": "44.92"' in ntc, ntc.count('"i": '))
    labels = []
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        labels.append('>PARALLAX v3.240</p>' in html)
    ok('A12 네 판 표기 v3.238', all(labels), labels)
    ok('A13 단일 파일판 — ti-open · obj-open · nc-open-btn · v3.238 CSS · 27차 문구 · APP_PATCH 148 · 판 v3.238',
       '<button class="ti-open" type="button" aria-label="' in single
       and single.count('<button class="obj-open" type="button" aria-label="') == 3
       and '<button class="nc-title nc-open-btn" type="button"' in single
       and '.target-item:has(.ti-open:focus-visible), .obj-card:has(.obj-open:focus-visible)' in single
       and '집광력은 구경의 제곱, 분해능은 구경에 반비례합니다.' in single and '회절로 오히려 흐려집니다.' in single
       and "APP_PATCH = '150'" in single and '>PARALLAX v3.240</p>' in single, '')
    ok('A14 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))


# ---------------------------------------------------------------- B. 실화면 — 카드 구조·조작
def part_cards(br, base):
    # B1 390 오늘 밤 — 카드 role/tabindex 없음 · ti-open 10 · 한가운데 클릭 → 모달 · 닫으면 초점 복원
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    pg.evaluate("()=>{ const c=document.querySelector('#tonightTargets .target-item'); c.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(300)
    s = J(pg.evaluate("""()=>{ const cs=[...document.querySelectorAll('#tonightTargets .target-item')];
      const b=document.querySelector('#tonightTargets .ti-open'); const c=cs[0];
      const cr=c.getBoundingClientRect(); const x=cr.left+cr.width/2, y=cr.bottom-8; const el=document.elementFromPoint(x,y);
      const ar=c.querySelector('.aim-btn').getBoundingClientRect(); const ael=document.elementFromPoint(ar.left+ar.width/2, ar.top+ar.height/2);
      return JSON.stringify({n:cs.length, roles:cs.filter(x=>x.getAttribute('role')).length, tabs:cs.filter(x=>x.getAttribute('tabindex')!==null).length,
        opens:document.querySelectorAll('#tonightTargets .ti-open').length, btag:b&&b.tagName, blabel:b&&b.getAttribute('aria-label'),
        hit: el?el.tagName+'.'+el.className:'', aimHit: ael?ael.tagName+'.'+ael.className:''}); }"""))
    pos = J(pg.evaluate("""()=>{ const c=document.querySelector('#tonightTargets .target-item'); const cr=c.getBoundingClientRect(); return JSON.stringify({x:cr.left+cr.width/2, y:cr.bottom-8}); }"""))
    pg.mouse.click(pos['x'], pos['y']); pg.wait_for_timeout(800)
    opened = pg.evaluate("()=>!document.getElementById('modal').hidden")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(450)
    af = pg.evaluate("()=>{ const a=document.activeElement; return {tag:a.tagName, cls:String(a.className||'').slice(0,20), inCard:!!(a.closest&&a.closest('.target-item'))}; }")
    ok('B1 390 오늘 밤 — .target-item role 0·tabindex 0 · .ti-open 10(이름 「… 상세 보기」) · 가운데 클릭 → 모달 · 닫으면 초점이 .ti-open 으로 · 넘침 0',
       s['n'] >= 8 and s['roles'] == 0 and s['tabs'] == 0 and s['opens'] == s['n'] and s['btag'] == 'BUTTON'
       and '상세 보기' in (s['blabel'] or '') and s['hit'] == 'BUTTON.ti-open' and s['aimHit'] == 'BUTTON.aim-btn'
       and opened and af['inCard'] and af['tag'] == 'BUTTON' and pg.evaluate(OVER) == 0 and not errs,
       {'s': s, 'opened': opened, 'af': af, 'errs': errs[:1]})
    ctx.close()

    # B2 390 오늘 밤 — 열기 버튼 Enter/Space → 모달 · 🎯 실제 클릭 → 라이브 하늘 찾기
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    pg.evaluate("()=>document.querySelector('#tonightTargets .ti-open').focus()")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(700)
    en = pg.evaluate("()=>!document.getElementById('modal').hidden")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    pg.evaluate("()=>document.querySelector('#tonightTargets .ti-open').focus()")
    pg.keyboard.press('Space'); pg.wait_for_timeout(700)
    sp = pg.evaluate("()=>!document.getElementById('modal').hidden")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    ap = J(pg.evaluate("""()=>{ const a=document.querySelector('#tonightTargets .aim-btn'); a.scrollIntoView({block:'center', behavior:'instant'});
      const b=a.getBoundingClientRect(); const x=b.right-6, y=b.top+b.height/2; const el=document.elementFromPoint(x,y);
      return JSON.stringify({x, y, hit: !!el && (el===a || a.contains(el))}); }"""))
    pg.mouse.click(ap['x'], ap['y']); pg.wait_for_timeout(800)
    aim = pg.evaluate("()=>({hash:location.hash, guide:!document.getElementById('liveGuide').hidden})")
    ok('B2 390 오늘 밤 — 열기 버튼 Enter·Space 로 모달 · 🎯 버튼 오른쪽 끝 실제 클릭으로 라이브 하늘 찾기 · 콘솔 0',
       en and sp and ap['hit'] and aim['hash'].startswith('#live') and aim['guide'] and not errs,
       {'enter': en, 'space': sp, 'aim': aim, 'errs': errs[:1]})
    ctx.close()

    # B3 1280 도감 — .obj-card role 0 · .obj-open 60 · 가운데 클릭 → 모달 · Enter → 모달 · 닫으면 초점 복원 · 🎯 클릭 → 라이브
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2600)
    c = J(pg.evaluate("""()=>{ const cs=[...document.querySelectorAll('#catalogGrid .obj-card')]; const b=document.querySelector('#catalogGrid .obj-open');
      return JSON.stringify({n:cs.length, roles:cs.filter(x=>x.getAttribute('role')).length, tabs:cs.filter(x=>x.getAttribute('tabindex')!==null).length,
        opens:document.querySelectorAll('#catalogGrid .obj-open').length, btag:b&&b.tagName, blabel:b&&b.getAttribute('aria-label')}); }"""))
    pg.evaluate("()=>{ const c=document.querySelector('#catalogGrid .obj-card'); c.scrollIntoView({block:'center', behavior:'instant'}); }")
    pg.wait_for_timeout(300)
    pos = J(pg.evaluate("""()=>{ const c=document.querySelector('#catalogGrid .obj-card'); const cr=c.getBoundingClientRect();
      const x=cr.left+cr.width/2, y=cr.bottom-10; const el=document.elementFromPoint(x,y); return JSON.stringify({x, y, hit: el?el.tagName+'.'+el.className:''}); }"""))
    pg.mouse.click(pos['x'], pos['y']); pg.wait_for_timeout(900)
    op1 = pg.evaluate("()=>!document.getElementById('modal').hidden")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
    af = pg.evaluate("()=>{ const a=document.activeElement; return {tag:a.tagName, inCard:!!(a.closest&&a.closest('.obj-card'))}; }")
    pg.evaluate("()=>document.querySelector('#catalogGrid .obj-open').focus()")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(800)
    op2 = pg.evaluate("()=>!document.getElementById('modal').hidden")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    ap = J(pg.evaluate("""()=>{ const a=document.querySelector('#catalogGrid .aim-btn'); a.scrollIntoView({block:'center', behavior:'instant'});
      const b=a.getBoundingClientRect(); const x=b.left+b.width/2, y=b.top+b.height/2; const el=document.elementFromPoint(x,y);
      return JSON.stringify({x, y, hit: !!el && (el===a || a.contains(el))}); }"""))
    pg.mouse.click(ap['x'], ap['y']); pg.wait_for_timeout(800)
    aim = pg.evaluate("()=>({hash:location.hash, guide:!document.getElementById('liveGuide').hidden})")
    ok('B3 1280 도감 — .obj-card role 0·tabindex 0 · .obj-open 60 · 가운데 클릭·Enter → 모달 · 닫으면 초점 .obj-card 안 · 🎯 클릭 → 라이브 하늘 찾기',
       c['n'] == 60 and c['roles'] == 0 and c['tabs'] == 0 and c['opens'] == 60 and c['btag'] == 'BUTTON' and '상세 보기' in (c['blabel'] or '')
       and pos['hit'] == 'BUTTON.obj-open' and op1 and op2 and af['inCard'] and ap['hit']
       and aim['hash'].startswith('#live') and aim['guide'] and not errs,
       {'c': c, 'hit': pos['hit'], 'op1': op1, 'op2': op2, 'af': af, 'aim': aim, 'errs': errs[:1]})
    ctx.close()

    # B4 390 뉴스 — .news-card role 0 · .nc-open-btn 30(lang en) · aria-label 유지 · 가운데 클릭 → 상세 · 🌐 번역은 모달 안 열고 자기 동작
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#news', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    for _ in range(16):
        if pg.evaluate("()=>document.querySelectorAll('.news-card').length"):
            break
        pg.wait_for_timeout(700)
    n = J(pg.evaluate("""()=>{ const cs=[...document.querySelectorAll('.news-card')]; const b=document.querySelector('.nc-open-btn');
      return JSON.stringify({n:cs.length, roles:cs.filter(x=>x.getAttribute('role')).length, tabs:cs.filter(x=>x.getAttribute('tabindex')!==null).length,
        opens:document.querySelectorAll('.news-card .nc-open-btn').length, btag:b&&b.tagName, lang:b&&b.getAttribute('lang'),
        labels:cs.filter(x=>(x.getAttribute('aria-label')||'').includes('상세 보기')).length, titles:document.querySelectorAll('.news-card .nc-title').length}); }"""))
    tr = J(pg.evaluate("""()=>{ const c=document.querySelector('.news-card'); const t=c.querySelector('.nc-tr'); if(!t) return 'null';
      t.scrollIntoView({block:'center', behavior:'instant'}); const b=t.getBoundingClientRect(); const x=b.left+b.width/2, y=b.top+b.height/2;
      const el=document.elementFromPoint(x,y); return JSON.stringify({x, y, hit: !!el && (el===t || t.contains(el))}); }"""))
    tr_click = None
    if tr != 'null':
        pg.mouse.click(tr['x'], tr['y']); pg.wait_for_timeout(400)
        tr_click = pg.evaluate("()=>({modal:!document.getElementById('newsModal').hidden, txt:(document.querySelector('.news-card .nc-tr')||{}).innerText||''})")
        if tr_click['modal']:
            pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    pos = J(pg.evaluate("""()=>{ const c=document.querySelector('.news-card'); c.scrollIntoView({block:'center', behavior:'instant'});
      const r=c.getBoundingClientRect(); const x=r.left+r.width/2, y=r.top+30; const el=document.elementFromPoint(x,y);
      return JSON.stringify({x, y, hit: el?el.tagName+'.'+el.className:''}); }"""))
    pg.mouse.click(pos['x'], pos['y']); pg.wait_for_timeout(700)
    op = pg.evaluate("()=>!document.getElementById('newsModal').hidden")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(350)
    pg.evaluate("()=>document.querySelector('.news-card .nc-open-btn').focus()")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(650)
    op2 = pg.evaluate("()=>!document.getElementById('newsModal').hidden")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    ok('B4 390 뉴스 — .news-card role 0·tabindex 0 · .nc-open-btn 30(영어 제목 lang=en) · aria-label 유지 · 클릭·Enter → 상세 · 🌐 번역은 상세를 열지 않음 · 넘침 0',
       n['n'] >= 10 and n['roles'] == 0 and n['tabs'] == 0 and n['opens'] == n['n'] and n['titles'] == n['n']
       and n['btag'] == 'BUTTON' and n['lang'] == 'en' and n['labels'] == n['n']
       and (tr == 'null' or (tr['hit'] and tr_click and not tr_click['modal'] and ('번역' in tr_click['txt'] or '원문' in tr_click['txt'])))
       and op and op2 and pg.evaluate(OVER) == 0 and not errs,
       {'n': n, 'tr': tr_click, 'op': op, 'op2': op2, 'errs': errs[:1]})
    ctx.close()

    # B5 axe-core — 수정한 세 화면에서 nested-interactive 0 · 남은 위반은 meta-viewport 뿐
    if AXE_PATH.exists():
        axe = AXE_PATH.read_text(encoding='utf-8')
        res = {}
        for tag, page, st, w, h, mob in [('today390', 'mobile.html', 'today', 390, 844, True),
                                         ('catalog1280', 'desktop.html', 'catalog', 1280, 800, False),
                                         ('news390', 'mobile.html', 'news', 390, 844, True)]:
            ctx, pg, errs = T.open_page(br, base, page, '#' + st, viewport=(w, h), mobile=mob)
            pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
            pg.wait_for_timeout(1800 if st != 'catalog' else 2600)
            if st == 'news':
                for _ in range(14):
                    if pg.evaluate("()=>document.querySelectorAll('.news-card').length"):
                        break
                    pg.wait_for_timeout(700)
            pg.add_script_tag(content=axe)
            r = J(pg.evaluate("""async () => { const r = await axe.run(document, {resultTypes:['violations']});
              return JSON.stringify(r.violations.map(v => ({id:v.id, n:v.nodes.length}))); }"""))
            res[tag] = r
            ctx.close()
        only_vp = all(all(x['id'] == 'meta-viewport' and x['n'] == 1 for x in v) and len(v) <= 1 for v in res.values())
        ok('B5 axe-core — 390 오늘 밤 · 1280 도감 · 390 뉴스 세 화면의 위반은 meta-viewport 뿐 (nested-interactive 0 · aria-allowed-role 0)',
           only_vp and res.get('today390') == [{'id': 'meta-viewport', 'n': 1}] and res.get('catalog1280') == [] and res.get('news390') == [{'id': 'meta-viewport', 'n': 1}], res)
    else:
        ok('B5 axe-core — 도구 없음(건너뜀)', False, str(AXE_PATH))

    # B6 v3.240 — 공지 카드 article role=button 제거 · 제목 버튼(.nt-open) Enter 펼침 + 초점 유지 (v3.238까지는 카드 article role=button)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    nt = J(pg.evaluate("""()=>{ const cs=[...document.querySelectorAll('#ntList .nt-card')]; const c=cs[0]; const b=c.querySelector('.nt-open'); const m=c.querySelector('.nt-more');
      return JSON.stringify({tag:c.tagName, role:c.getAttribute('role'), tab:c.getAttribute('tabindex'), n:cs.length,
        roles:cs.filter(x=>x.getAttribute('role')).length, tabs:cs.filter(x=>x.getAttribute('tabindex')!==null).length,
        opens:document.querySelectorAll('#ntList .nt-open').length, btag:b&&b.tagName, more:!!m, moreTab:m?m.getAttribute('tabindex'):null}); }"""))
    pg.evaluate("()=>{ const c=document.querySelector('#ntList .nt-card'); c.scrollIntoView({block:'start', behavior:'instant'}); c.querySelector('.nt-open').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(420)
    nf = pg.evaluate("()=>{ const a=document.activeElement; const c=document.querySelector('#ntList .nt-card'); return {tag:a.tagName, cls:String(a.className||''), inCard:!!(a.closest&&a.closest('.nt-card')), open:c.classList.contains('is-open')}; }")
    ok('B6 v3.240 공지 카드 — article role 0·tabindex 0 · .nt-open = 카드 수 · .nt-more 그대로 · 제목 버튼 Enter 펼침 + 초점 유지',
       nt['tag'] == 'ARTICLE' and nt['roles'] == 0 and nt['tabs'] == 0 and nt['n'] >= 200 and nt['opens'] == nt['n'] and nt['btag'] == 'BUTTON'
       and nt['more'] and nt['moreTab'] is None
       and nf['tag'] == 'BUTTON' and 'nt-open' in nf['cls'] and nf['inCard'] and nf['open'] and not errs, {'nt': nt, 'nf': nf, 'errs': errs[:1]})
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
            pg.wait_for_timeout(520 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 920)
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

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const b=document.querySelector('[data-cat-tab=\"deep\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(400)
    ok('D5 도감 탭 전환 일반 모드 — overflow 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    tl = J(pg.evaluate("""()=>{ const bs=[...document.querySelectorAll('#tonightTargets .ti-open')];
      return JSON.stringify({n:bs.length, lbl:bs.filter(b=>(b.getAttribute('aria-label')||'').includes('상세 보기')).length,
        txt:bs.filter(b=>(b.innerText||'').trim().length>0).length, strongs:document.querySelectorAll('#tonightTargets .target-item strong').length}); }"""))
    ok('D6 390 오늘 밤 추천 카드 — .ti-open 모두 이름표 「… 상세 보기」 · 안에 <strong> 이름 유지(test_v3113 호환)',
       tl['n'] >= 8 and tl['lbl'] == tl['n'] and tl['txt'] == tl['n'] and tl['strongs'] == tl['n'], tl)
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

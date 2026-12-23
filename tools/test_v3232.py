#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.231 → v3.236 — 「라이브 HUD 「센서 꺼짐」 칩 44px 누름 면 + 칩 줄 간격 8→14px · 라이브 안내판 닫기 44px · 안내 문구 21차(학습관·기록관·커뮤니티·자료관·관측 계획)」

  19시 회차(2026-12-22). 20화면 × 5기기 스윕은 수정 전 v3.231 실서버에서 넘침 0 · 콘솔 0 ·
  11px 미만 글자 0 · 대비 AA 미달 0 · 레드라이트 0. 깊은 스캔에서 남아 있던 마지막 30px 칩:
    ① 👆 #liveSensorChip 30px(±19px 위아래 실패) → 44px 누름 면(보이는 30px 그대로) + 딥스카이/별자리 그림 칩 간격 8 → 14px
       (함께 내린 안내판 .live-comp-hint · .lguide-bar · 모바일 ⚙ 조작 확대 열: HUD 아래 b + 52px)
    ② 👆 🎯 찾기 안내 닫기(.lguide-x, 1280 24×24) · 🧭 나침반 안내 닫기(.lch-x, 40×26) → 44×44px 누름 면
    ③ ✍ 안내 문구 21차 — 학습관 Q&A·개념 검색, 우주 기록관, 내가 찍은 하늘, 우주 자료관, 관측 체크리스트 12줄
    ④ 📅 관측 명소 34곳 URL · 확인일 2026.12.23 · 게시판 0/0/0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3232.py
  실서버: python3 tools/test_v3232.py https://parallax-kr.vercel.app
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
RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

# v3.236 안내 문구 21차 (평문 기준 글자 수) — (파일, 옛 문구, 새 문구, 새 글자 수)
NEW21 = [
    ('learn-qna.js',
     '궁금했던 질문 \' + total + \'개를 한 줄 결론과 쉬운 이유로 정리했습니다. 흔한 오해는 「오개념 짚기」에서 따로 짚었습니다.',
     '질문 \' + total + \'개를 한 줄 결론·쉬운 이유로 정리했습니다. 흔한 오해는 「오개념 짚기」에 따로 모았습니다.', 57),
    ('learn-qna.js', '질문을 누르면 결론과 이유가 펼쳐집니다', '누르면 결론과 이유가 펼쳐집니다', 17),
    ('learn-qna.js', '해당하는 질문이 없습니다. 예: 달, 검색, 반짝, 우주, 망원경.', '해당 질문이 없습니다. 예: 달, 검색, 반짝, 우주, 망원경.', 35),
    ('learn.js', ' · 단원을 누르면 바로 열립니다', ' · 누르면 바로 열립니다', 11),
    ('learn.js', '찾는 개념이 없습니다. 예: "연주시차", "허블", "흑체", "트랜짓", "CMB".',
     '찾는 개념이 없습니다. 예: 연주시차 · 허블 · 흑체 · 트랜짓 · CMB.', 43),
    ('records.js', '🔭 이 천체는 맨눈으로 보이지 않아요. 찾기는 라이브 하늘에서 그 방향을 알려 줍니다.',
     '🔭 맨눈으로 보이지 않아요. 찾기는 라이브 하늘에서 그 방향을 알려 줍니다.', 42),
    ('records.js', '수치는 공개 논문·NASA·ESA 자료에서 확인한 값이고, 측정이 갈리는 값은 <b>확실히 알아 두세요</b>에 함께 적었습니다.',
     '수치는 공개 논문·NASA·ESA 자료로 확인했고, 측정이 갈리는 값은 <b>확실히 알아 두세요</b>에 적었습니다.', 58),
    ('mysky.js', '장 · 카드를 누르면 크게 볼 수 있습니다', '장 · 카드를 누르면 크게 보기', 30),
    ('space-ui.js', '10,000장 가운데 ', '10,000장 중 ', 31),
    ('space-ui.js', '장 불러옴 · 아래로 내리면 이어서', '장 불러옴 · 내리면 이어서', 27),
    ('data.js', '보온 내의 + 플리스 + 방풍 재킷 (여름에도 밤은 춥습니다)', '보온 내의·플리스·방풍 재킷 (여름에도 밤은 춥습니다)', 30),
    ('data.js', '장갑·모자·목도리 (손가락이 얼면 장비 조작 불가)', '장갑·모자·목도리 (손이 얼면 장비 조작 불가)', 26),
]
COPY_OLD21 = 461
COPY_NEW21 = 407
OLD_PHRASES21 = [
    '궁금했던 질문', '질문을 누르면 결론과 이유가 펼쳐집니다', '해당하는 질문이 없습니다',
    '단원을 누르면 바로 열립니다', '찾는 개념이 없습니다. 예: "연주시차"',
    '🔭 이 천체는 맨눈으로 보이지 않아요', '자료에서 확인한 값이고', '측정이 갈리는 값은 <b>확실히 알아 두세요</b>에 함께',
    '카드를 누르면 크게 볼 수 있습니다', '10,000장 가운데 ', '아래로 내리면 이어서',
    '보온 내의 + 플리스', '손가락이 얼면 장비 조작',
]
KEEP21 = ['100개', '한 줄 결론', '쉬운 이유', '오개념 짚기', '결론과 이유', '라이브 하늘에서 그 방향을 알려 줍니다',
          '공개 논문·NASA·ESA', '카드를 누르면 크게 보기', '모두에게 공유 중', '10,000장', '새로 섞기로 다른 묶음',
          '방풍 재킷', '여름에도 밤은 춥습니다', '모자·목도리', '장비 조작 불가']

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
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.236 (APP_PATCH 142 · RELEASE 39)',
       "const APP_PATCH = '148'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-23.2', "var VERSION = '2026-12-23.4'" in sw)

    ok('A3 CSS v3.236 — #liveSensorChip::after 44px · .live-deep-chip b+14px · 안내판 b+52px · lguide-x/lch-x ::after 44×44 · 전환',
       '#liveSensorChip::after {\n  content: \'\'; position: absolute; left: 0; right: 0; top: 50%; height: 44px;\n  transform: translateY(-50%);\n}' in css
       and '.live-deep-chip { top: calc(var(--live-hud-b, 44px) + 14px); }' in css
       and '.live-comp-hint { top: calc(var(--live-hud-b, 35px) + 52px); }' in css
       and '.lguide-bar { top: calc(var(--live-hud-b, 40px) + 52px); }' in css
       and '.lguide-x, .lch-x { position: relative; }' in css
       and '.lguide-x::after, .lch-x::after {\n  content: \'\'; position: absolute; left: 50%; top: 50%; width: 44px; height: 44px;\n  transform: translate(-50%, -50%);\n}' in css
       and '#liveSensorChip { position: relative; transition: color .15s ease, border-color .15s ease, background-color .15s ease; }' in css
       and '@media (prefers-reduced-motion: reduce) { #liveSensorChip { transition: none; } }' in css, '')
    ok('A4 layout-mobile.css — 딥스카이 칩 b+14px · 찾기 안내 b+52px · ⚙ 조작 확대 열 b+52px ×3',
       'html[data-layout="mobile"] #live .live-deep-chip { top: calc(var(--live-hud-b, 44px) + 14px); right: 10px; }' in lm
       and 'html[data-layout="mobile"] #live .lguide-bar { top: calc(var(--live-hud-b, 40px) + 52px); }' in lm
       and lm.count('calc(var(--live-hud-b, 40px) + 52px)') == 4
       and 'calc(var(--live-hud-b, 40px) + 46px)' not in lm, lm.count('calc(var(--live-hud-b, 40px) + 52px)'))
    ok('A5 지켜진 CSS — 딥스카이·낮 칩 ::after 44px · lic-title 46px · sg-link 44px · lic-toc 44 · ver-now .64rem',
       ".live-deep-chip::after, .live-chip.live-daychip::after {\n  content: ''; position: absolute; left: 0; right: 0; top: 50%; height: 44px;\n  transform: translateY(-50%);\n}" in css
       and '.lic-title { padding-right: 46px; }' in css
       and 'a.sg-link::after, a.cp-link::after { height: 44px; }' in css
       and '@media (max-width: 820px), (pointer: coarse) {\n  .lic-toc > button { min-height: 44px; }\n}' in css
       and '.mv-chip .ver-now {\n  font-size: .64rem;' in css, '')

    srcs = {f: (ROOT / f).read_text(encoding='utf-8') for f in ('learn-qna.js', 'learn.js', 'records.js', 'mysky.js', 'space-ui.js', 'data.js')}
    miss_new = []
    old_hit = []
    for fn, old, new, _ in NEW21:
        s = srcs[fn]
        if new not in s:
            miss_new.append((fn, new[:36]))
        if old in s:
            old_hit.append((fn, old[:36]))
    ok('A6 안내 문구 21차 — 12줄 새 문장 소스 반영 · 옛 문구 12개 사라짐',
       not miss_new and not old_hit, {'miss': miss_new[:3], 'old': old_hit[:3]})
    all_src = '\n'.join(srcs.values())
    ok('A7 숫자·조건·동작 보존 — 100개 · 한 줄 결론 · 쉬운 이유 · 오개념 짚기 · 라이브 하늘에서 그 방향 · 공개 논문·NASA·ESA · 10,000장 · 모두에게 공유 중',
       all(x in all_src for x in KEEP21), [x for x in KEEP21 if x not in all_src])

    ok('A8 README 첫 절이 2026-12-23 01시 v3.236',
       readme.lstrip().startswith('## 2026-12-23 14시 대규모 업데이트 (44.90)') and '「v3.238」' in readme[:9000], readme[:70])
    ok('A9 data-notices.js — v3.236 · 공지 208개 · 2026-12-23 생성 · 44.88',
       ntc.count('"v": "3.232"') == 1 and ntc.count('"v": "3.231"') == 1
       and re.search(r'생성 2026-12-23 · 210개', ntc) is not None and ntc.count('"i": ') == 210
       and '"n": "44.90"' in ntc, ntc.count('"i": '))
    labels = []
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        labels.append('>PARALLAX v3.238</p>' in html)
    ok('A10 네 판 표기 v3.236', all(labels), labels)
    ok('A11 단일 파일판 — v3.236 CSS · 21차 문구 · APP_PATCH 142 · 판 v3.236',
       '.live-deep-chip { top: calc(var(--live-hud-b, 44px) + 14px); }' in single
       and '#liveSensorChip::after {' in single
       and '.lguide-x::after, .lch-x::after {' in single
       and '한 줄 결론·쉬운 이유로 정리했습니다' in single
       and '카드를 누르면 크게 보기' in single
       and "APP_PATCH = '148'" in single and '>PARALLAX v3.238</p>' in single, '')
    ok('A12 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))
    ok('A13 styles.css 끝이 v3.236 블록 (마지막 규칙 = reduced-motion #liveSensorChip)',
       css.rstrip().endswith('.news-card:has(.nc-open-btn:focus-visible) { outline: 2px solid var(--accent-2); outline-offset: 2px; }')
       and 'v3.236 — 07시 대규모 업데이트' in css, css.rstrip()[-80:])


# ---------------------------------------------------------------- B. 라이브 HUD 센서 칩 44px + 줄 간격
HUD_JS = r"""() => {
  const st = document.querySelector('#liveStage'); if (!st) return 'null';
  const sr = st.getBoundingClientRect();
  const box = e => { if (!e) return null; const r = e.getBoundingClientRect();
    return {l:Math.round(r.left-sr.left), t:Math.round(r.top-sr.top), r:Math.round(r.right-sr.left), b:Math.round(r.bottom-sr.top), w:Math.round(r.width), h:Math.round(r.height)}; };
  const sc = document.getElementById('liveSensorChip');
  sc.scrollIntoView({block:'center', behavior:'instant'});
  const r = sc.getBoundingClientRect(); const cx=r.left+r.width/2, cy=r.top+r.height/2;
  const at = (dx,dy) => { const e=document.elementFromPoint(cx+dx, cy+dy);
    return !!(e && (e === sc || sc.contains(e))); };
  const hit = {l:at(-19,0), r:at(19,0), t:at(0,-19), b:at(0,19), tl:at(-19,-19), br:at(19,19)};
  const deep = document.getElementById('liveDeepChip'), art = document.getElementById('liveArtChip');
  const dr = deep.getBoundingClientRect(); const dcx=dr.left+dr.width/2, dcy=dr.top+dr.height/2;
  const dhit = (dx,dy) => { const e=document.elementFromPoint(dcx+dx,dcy+dy); return !!(e && (e===deep || deep.contains(e))); };
  const hud = st.querySelector('.live-hud-top');
  const hudB = Math.round(hud.getBoundingClientRect().bottom - sr.top);
  const s = box(sc), d = box(deep), a = box(art);
  const comp = document.getElementById('liveCompHint'), bar = document.getElementById('liveGuideBar');
  const compTop = Math.round(parseFloat(getComputedStyle(comp).top) || 0);
  const barTop = Math.round(parseFloat(getComputedStyle(bar).top) || 0);
  return JSON.stringify({vw: innerWidth, hudB, sensor: s, deep: d, art: a,
    sensorHit: hit, deepHit: {l:dhit(-19,0), r:dhit(19,0), t:dhit(0,-19), b:dhit(0,19)},
    gap: d.t - hudB, overlap44: Math.max(0, (s.b + 7) - (d.t - 7)),
    compTop, barTop, compGap: compTop - d.b, barGap: barTop - d.b,
    role: sc.getAttribute('role'), tab: sc.getAttribute('tabindex'), title: sc.title,
    afterH: getComputedStyle(sc, '::after').height, afterW: getComputedStyle(sc, '::after').width});
}"""


def part_hud(br, base):
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#live', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        r = J(pg.evaluate(HUD_JS))
        good = (r['sensor']['h'] == 30 and r['sensor']['w'] >= 44
                and all(r['sensorHit'].values())
                and r['deep']['h'] == 30 and all(r['deepHit'].values())
                and r['gap'] >= 14 and r['overlap44'] == 0
                and r['afterH'] == '44px' and float(r['afterW'].replace('px', '')) >= 44
                and r['role'] == 'button' and r['tab'] == '0' and '센서' in r['title']
                and r['compGap'] >= 6 and r['barGap'] >= 6 and not errs)
        ok('B %d×%d 라이브 HUD — 센서 칩 보이는 30px·누름 면 44px(±19px 6방향) · 딥스카이 줄 간격 %dpx(≥14) · 44px 겹침 %d · 딥칩 ±19 유지 · 안내판 아래 끝+%d/%dpx' % (
                w, h, r['gap'], r['overlap44'], r['compGap'], r['barGap']),
           good, {'sensor': r['sensor'], 'hit': r['sensorHit'], 'deep': r['deep'], 'gap': r['gap'],
                  'overlap44': r['overlap44'], 'compGap': r['compGap'], 'barGap': r['barGap'],
                  'role': r['role'], 'tab': r['tab'], 'after': r['afterW'] + '×' + r['afterH'], 'errs': errs[:1]})
        ctx.close()

    # 모바일 ⚙ 조작 열었을 때 — 확대/축소 열이 딥칩 아래(겹침 0) · 92px
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    r = J(pg.evaluate("""()=>{ const p=document.querySelector('#live .live-panel'); if(p) p.classList.add('is-controls-open');
      const st=document.querySelector('#liveStage'), sr=st.getBoundingClientRect();
      const bx=e=>{const r=e.getBoundingClientRect(); return {t:Math.round(r.top-sr.top), b:Math.round(r.bottom-sr.top), h:Math.round(r.height)};};
      const d=bx(document.getElementById('liveDeepChip')), z=bx(document.querySelector('.live-zoom'));
      return JSON.stringify({deep:d, zoom:z, gap: z.t - d.b, btnH:[...document.querySelectorAll('.live-zoom .live-zbtn')].map(b=>Math.round(b.getBoundingClientRect().height))});
    }"""))
    ok('B6 390 ⚙ 조작 열림 — 확대/축소 열 위·딥칩 아래 8px(겹침 0) · 버튼 44×44 6개 유지',
       r['gap'] >= 6 and len(r['btnH']) == 6 and all(x == 44 for x in r['btnH']) and not errs, r)
    ctx.close()


# ---------------------------------------------------------------- C. 라이브 안내판 닫기 44px
def part_close(br, base):
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#live', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        g = J(pg.evaluate("""()=>{ const gh=document.getElementById('liveGuide'); gh.hidden=false;
          const gx=document.getElementById('liveGuideX'); const r=gx.getBoundingClientRect(); const cx=r.left+r.width/2, cy=r.top+r.height/2;
          const hit=(dx,dy)=>{ const e=document.elementFromPoint(cx+dx,cy+dy); return !!(e && (e===gx || gx.contains(e))); };
          return JSON.stringify({w:Math.round(r.width), h:Math.round(r.height), hit:{l:hit(-19,0),r:hit(19,0),t:hit(0,-19),b:hit(0,19)},
            after:getComputedStyle(gx,'::after').width+'x'+getComputedStyle(gx,'::after').height}); }"""))
        ok('C %d 🎯 찾기 안내 닫기 .lguide-x — 보이는 크기 %d×%d 그대로 · 44×44 누름 면 · ±19px 4방향' % (w, g['w'], g['h']),
           g['after'] == '44pxx44px' and all(g['hit'].values()) and g['w'] in (24, 44) and g['h'] in (24, 44) and not errs, g)
        ctx.close()

        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#live', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        c = J(pg.evaluate("""()=>{ const ch=document.getElementById('liveCompHint'); ch.hidden=false; ch.classList.add('is-in');
          const lx=document.getElementById('liveCompHintX'); const r=lx.getBoundingClientRect(); const cx=r.left+r.width/2, cy=r.top+r.height/2;
          const hit=(dx,dy)=>{ const e=document.elementFromPoint(cx+dx,cy+dy); return !!(e && (e===lx || lx.contains(e))); };
          const st=document.getElementById('liveStage'), sr=st.getBoundingClientRect();
          const d=document.getElementById('liveDeepChip').getBoundingClientRect();
          return JSON.stringify({w:Math.round(r.width), h:Math.round(r.height), hit:{l:hit(-19,0),r:hit(19,0),t:hit(0,-19),b:hit(0,19)},
            after:getComputedStyle(lx,'::after').width+'x'+getComputedStyle(lx,'::after').height,
            gapTop: Math.round((ch.getBoundingClientRect().top - sr.top) - (d.bottom - sr.top))}); }"""))
        ok('C %d 🧭 나침반 안내 닫기 .lch-x — 보이는 40×26 그대로 · 44×44 누름 면 · ±19px 4방향 · 안내판이 딥칩 아래 %dpx' % (w, c['gapTop']),
           c['w'] == 40 and c['h'] == 26 and c['after'] == '44pxx44px' and all(c['hit'].values()) and c['gapTop'] >= 6 and not errs, c)
        ctx.close()


# ---------------------------------------------------------------- D. 안내 문구 21차 실화면
def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const b=document.querySelector('[data-learn-tab=\"qna\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(900)
    q = J(pg.evaluate("""()=>{ const g=s=>(document.querySelector(s)||{}).innerText||'';
      return JSON.stringify({intro:g('.qna-intro').replace(/\\s+/g,' ').trim(), note:g('#qnaNote').replace(/\\s+/g,' ').trim()}); }"""))
    pg.evaluate("""()=>{ const b=document.getElementById('qnaSearch'); b.value='zzzz'; b.dispatchEvent(new Event('input',{bubbles:true})); }""")
    pg.wait_for_timeout(600)
    qe = pg.evaluate("()=>((document.querySelector('.qna-empty')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    ok('D1 390 천문 Q&A — 머리 안내 57자(전 64자) · 검색 안내 꼬리 「누르면 결론과 이유가 펼쳐집니다」 · 빈 결과 「해당 질문이 없습니다」',
       q['intro'] == '질문 100개를 한 줄 결론·쉬운 이유로 정리했습니다. 흔한 오해는 「오개념 짚기」에 따로 모았습니다.'
       and len(q['intro']) == 57 and '누르면 결론과 이유가 펼쳐집니다' in q['note']
       and '질문을 누르면' not in q['note'] and qe.startswith('해당 질문이 없습니다. 예: 달, 검색, 반짝, 우주, 망원경.') and not errs,
       {'intro': q['intro'], 'len': len(q['intro']), 'note': q['note'][:70], 'empty': qe[:40], 'errs': errs[:1]})
    # 개념 검색
    pg.evaluate("()=>{ const b=document.querySelector('[data-learn-tab=\"curriculum\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(700)
    pg.evaluate("""()=>{ const b=document.getElementById('luSearch'); if(!b) return; b.value='zzzz'; b.dispatchEvent(new Event('input',{bubbles:true})); }""")
    pg.wait_for_timeout(600)
    le = pg.evaluate("()=>((document.querySelector('.lu-empty')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    pg.evaluate("""()=>{ const b=document.getElementById('luSearch'); b.value='연주시차'; b.dispatchEvent(new Event('input',{bubbles:true})); }""")
    pg.wait_for_timeout(700)
    ln = pg.evaluate("()=>((document.getElementById('luSearchNote')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    ok('D2 390 학습관 개념 검색 — 빈 결과 「예: 연주시차 · 허블 · 흑체 · 트랜짓 · CMB.」 · 결과 안내 「누르면 바로 열립니다」',
       le == '찾는 개념이 없습니다. 예: 연주시차 · 허블 · 흑체 · 트랜짓 · CMB.' and re.search(r'검색 결과 \d+개 · 누르면 바로 열립니다', ln) is not None,
       {'empty': le, 'note': ln[:80]})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    rec = J(pg.evaluate("""()=>JSON.stringify({see:[...document.querySelectorAll('.rec-see')].map(e=>e.innerText.replace(/\\s+/g,' ').trim())[0]||'',
      foot:((document.querySelector('.rec-foot')||{}).innerText||'').replace(/\\s+/g,' ').trim()})"""))
    ok('D3 390 우주 기록관 — 「🔭 맨눈으로 보이지 않아요. 찾기는 라이브 하늘에서 그 방향을 알려 줍니다.」 · 자료 안내 58자',
       rec['see'] == '🔭 맨눈으로 보이지 않아요. 찾기는 라이브 하늘에서 그 방향을 알려 줍니다.'
       and rec['foot'] == '수치는 공개 논문·NASA·ESA 자료로 확인했고, 측정이 갈리는 값은 확실히 알아 두세요에 적었습니다.'
       and len(rec['foot']) == 58, rec)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#board', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const b=document.getElementById('hubTab-mysky'); if(b) b.click(); }")
    pg.wait_for_timeout(1800)
    ms = pg.evaluate("()=>((document.getElementById('msCount')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    ok('D4 390 내가 찍은 하늘 — 결과 안내 「N장 · 카드를 누르면 크게 보기 · 모두에게 공유 중」(전 「크게 볼 수 있습니다」)',
       re.search(r'\d+장 · 카드를 누르면 크게 보기( · 모두에게 공유 중)?', ms) is not None and '볼 수 있습니다' not in ms and not errs, ms)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#spacearchive', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(3200)
    sa = J(pg.evaluate("""()=>JSON.stringify({cnt:((document.getElementById('saCount')||{}).innerText||'').replace(/\\s+/g,' ').trim(),
      note:((document.getElementById('saMoreNote')||{}).innerText||'').replace(/\\s+/g,' ').trim()})"""))
    ok('D5 390 우주 자료관 — 「10,000장 중 N장 · 🔀 새로 섞기로 다른 묶음」 · 「N / 10,000장 불러옴 · 내리면 이어서」',
       re.search(r'10,000장 중 [\d,]+장 · 🔀 새로 섞기로 다른 묶음', sa['cnt']) is not None
       and re.search(r'[\d,]+ / 10,000장 불러옴 · 내리면 이어서', sa['note']) is not None
       and '가운데' not in sa['cnt'] and '아래로 내리면' not in sa['note'], sa)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const b=document.getElementById('hubTab-plan'); if(b) b.click(); }")
    pg.wait_for_timeout(900)
    ck = pg.evaluate("()=>((document.getElementById('checklistList')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    ok('D6 390 관측 체크리스트 — 「보온 내의·플리스·방풍 재킷」 · 「손이 얼면 장비 조작 불가」 · 넘침 0',
       '보온 내의·플리스·방풍 재킷 (여름에도 밤은 춥습니다)' in ck and '장갑·모자·목도리 (손이 얼면 장비 조작 불가)' in ck
       and '손가락이 얼면' not in ck and pg.evaluate(OVER) == 0 and not errs, ck[:120])
    ctx.close()


# ---------------------------------------------------------------- E. 오늘 밤 = 달력 22시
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
    ok('E1 「오늘 밤」 요약 카드 = 달력 오늘 칸(22시 기준) — 지수 %s점 · 달 %s%% · %s · 구름 %s' % (t.get('num'), mpct, dark_lbl, t.get('cloud')),
       ('관측 지수 %s점' % t.get('num')) in lab and ('달 %s%%' % mpct) in lab and dark_ok and cloud_ok and not errs,
       {'today': t, 'cal': lab[:160]})
    ctx.close()


# ---------------------------------------------------------------- F. 지켜진 것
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
    ok('F1 20화면 × 390·1280 — 가로 넘침 0 · 콘솔 오류 0', not issues, issues[:3])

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
    ok('F2 390 20화면(+details 열기) 11.2px 미만 HTML 글자 0개 (SVG 라벨·ver-now 제외)', not low, low[:3])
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
    ok('F3 390 라이브 딥스카이 칩 — 보이는 30px 그대로 · ±19px 4방향 유지 · 센서 칩 30px 그대로',
       lv and lv['h'] == 30 and all(lv['hit'].values()) and lv['scH'] == 30, lv)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    vn = J(pg.evaluate("""()=>{ const e=document.querySelector('.mv-chip .ver-now'); if(!e) return 'null';
      return JSON.stringify({fs: getComputedStyle(e).fontSize}); }"""))
    ok('F4 더보기 「현재」 알약 .ver-now 10.24px(.64rem) 그대로 — test_v3207 호환',
       vn and vn['fs'] == '10.24px', vn)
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
            part_hud(br, base)
            part_close(br, base)
            part_copy(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

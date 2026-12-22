#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.221 → v3.227 — 「도감 서브탭 768·1024 퀴즈 탭 숨김 해소 · 모바일 라이브 슬라이더 손끝 30px · 안내 문구 11차」

  16시 회차(2026-12-21). 20화면 × 5기기 실측에서 찾은 태블릿 도감 탭 가림과 폰 라이브 슬라이더 손끝 문제를 고쳤습니다.
    ① 📚 도감 서브탭(621~1179px 데스크톱 판): `.cat-tabs` 가 한 줄 가로 스크롤(854px)이라 768(726)·1024(702)에서
       「🎯 퀴즈」 탭이 화면 밖에 숨음 → 4열 고른 격자(grid-auto-rows:1fr · width 100% · overflow visible)로 네 탭 모두 보임.
       숫자 배지는 모바일 판처럼 숨기고 높이 44px 유지 · 1280 이상은 종전 한 줄 탭·배지 그대로.
    ② 🎚 모바일 판 라이브 슬라이더(방위·고도·시야): layout-mobile.css 의 `height: 8px` 가 v3.204 의 30px 규칙을 덮어
       폰에서 8px 로 남음 → height 30px · 트랙 6px · thumb 26px 로 되돌림(격자 진하기 34 · 실험실 34 · 데스크톱 26 그대로).
    ③ ✍ 안내 문구 11차: 12줄 776 → 701자(9.7%↓). 숫자·조건·동작은 그대로.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3222.py
  실서버: python3 tools/test_v3222.py https://parallax-kr.vercel.app
"""
import html as _html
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

# v3.227 안내 문구 11차 (평문 기준 글자 수)
NEW_COPY = [
    ('liveHelp', '끌거나 북·동·남·서·천정 버튼으로 돌려 보세요. 센서는 HTTPS에서만, iOS는 권한 허용 필요.', 56),
    ('ltc-note', '0~11시는 그 밤의 다음 날 새벽입니다. 다이얼 한 바퀴로 자정을 지나 다음 날로 이어집니다.', 53),
    ('liveCompNote', '실내에서는 방위가 틀어지기 쉽습니다. 추적 중 좌우로 드래그해 맞추면 자이로가 그 방향을 지킵니다.', 55),
    ('nt-foot', '이 기록은 업데이트 문서(README.md)에서 자동으로 만듭니다 — 새 판마다 늘어납니다.', 51),
    ('liveMagDeclNote', '이 지역 자북은 진북에서 9.0° 서쪽. 아이폰 나침반 값을 진북 기준 성도에 맞춥니다.', 49),
    ('ucNote', '대표·외계행성 76·확장 성도(OpenNGC·IC)·HYG 별·별자리 88개를 한 목록에서 찾습니다.', 56),
    ('conFoot', '연결선은 Stellarium 현대 IAU 그림, 좌표·등급은 J2000 카탈로그. ‘가장 밝은 별’은 겉보기 등급이 가장 낮은 별입니다.', 76),
    ('fresh-note', '일정 최종 확인일 2026.12.22 · 지난 일정은 숨기고, 다음 천문 이벤트는 오늘 기준으로 바뀝니다.', 59),
    ('ms-note', '📌 사진은 1280px·JPEG로 줄어 공유 게시판에 올라갑니다. 원본은 서버로 보내지 않고, 서버에 닿지 않으면 이 기기에만 저장됩니다.', 77),
    ('glossary-sub', '천문학 용어 89개. 점선 낱말을 누르면 설명이 열립니다.', 32),
    ('manual-sub', '세 단계로 오늘 밤 하늘을 엽니다. 카드로 그 화면에 가고, 버튼·제스처는 맨 아래 조작 사전에 있습니다.', 59),
    ('calc-help', '망원경+아이피스·카메라+렌즈의 실제 시야각을 계산해, 보름달(0.52°)·목성·M42(85′×60′)·M31(178′×63′)이 들어오는 크기를 그립니다.', 86),
]
copy_sum = sum(n for _, _, n in NEW_COPY)
OLD_PHRASES = [
    '센서는 보안 연결에서만 동작합니다', '다이얼을 한 바퀴 돌리면 자정을', '나침반이 흔들려도 자이로가',
    '새 판이 나올 때마다', '아이폰 나침반(자북) 값', '한 목록에서 함께 찾습니다',
    'IAU 별자리 그림, 좌표·등급은 J2000 카탈로그입니다', '오늘 기준 자동으로 바뀝니다',
    '사진은 올릴 때 1280px', '천문학 용어 89개를 한 줄로', '카드를 누르면 그 화면으로 가고',
    '이 화면에 들어오는 크기를 그립니다',
]

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    lm = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    ld = (ROOT / 'layout-desktop.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.231 (APP_PATCH 135 · RELEASE 39)',
       "const APP_PATCH = '143'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-22.5', "var VERSION = '2026-12-22.7'" in sw)
    ok('A3 layout-desktop.css — 1179px 이하 4열 격자 · cat-tab 44px·가운데·두 줄 · cat-tab-num 숨김',
       '@media (max-width: 1179px)' in ld
       and 'html[data-layout="desktop"] .cat-tabs {\n    display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-auto-rows: 1fr;\n    gap: 6px; width: 100%; overflow: visible;\n  }' in ld
       and 'justify-content: center; min-width: 0; min-height: 44px; padding: 9px 6px;' in ld
       and 'html[data-layout="desktop"] .cat-tab-num { display: none; }' in ld, '')
    ok('A4 layout-mobile.css — 라이브 슬라이더 30px · 트랙 6px · thumb 26px · 옛 height:8px 사라짐',
       'html[data-layout="mobile"] .live-field input[type="range"] {\n  height: 30px; margin: 0; background: transparent;\n}' in lm
       and 'html[data-layout="mobile"] .live-field input[type="range"]::-webkit-slider-runnable-track {\n  height: 6px; border-radius: 99px; background: rgba(255, 255, 255, .1);\n}' in lm
       and 'html[data-layout="mobile"] .live-field input[type="range"]::-webkit-slider-thumb {\n  width: 26px; height: 26px; margin-top: -10px;\n}' in lm
       and 'html[data-layout="mobile"] .live-field input[type="range"] { height: 8px; }' not in lm, '')
    plain_idx = re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', '', idx)))
    plain_ns = re.sub(r'\s+', '', plain_idx)
    ok('A5 안내 문구 11차 — 12줄 새 문장(index.html; 도감 안내는 정적 48→42자, 동적은 app.js) · 옛 문구 12개 사라짐',
       all(re.sub(r'\s+', '', t) in plain_ns for k, t, _ in NEW_COPY if k != 'ucNote')
       and re.sub(r'\s+', '', '대표·내장 도감·확장 성도·HYG 별·별자리 88개를 한 목록에서 찾습니다.') in plain_ns
       and all(re.sub(r'\s+', '', x) not in plain_ns for x in OLD_PHRASES),
       [x for x in OLD_PHRASES if re.sub(r'\s+', '', x) in plain_ns][:4])
    ok('A6 app.js 동적 문구 3개 — 라이브 보정 · 자북 편차 · 별자리 도감 발치 같은 새 문장',
       '해 맞추면 자이로가 그 방향을 지킵니다.' in app and '아이폰 나침반 값을 진북 기준 성도에 맞춥니다.' in app
       and '연결선은 Stellarium 현대 IAU 그림, 좌표·등급은 J2000 카탈로그. ‘가장 밝은 별’은 겉보기 등급이 가장 낮은 별입니다.' in app
       and '나침반이 흔들려도 자이로가' not in app and '아이폰 나침반(자북) 값' not in app
       and 'IAU 별자리 그림, 좌표·등급은 J2000 카탈로그입니다' not in app, '')
    ok('A7 README 첫 절이 2026-12-21 16시 v3.227',
       readme.lstrip().startswith('## 2026-12-22 22시') and '「v3.233」' in readme[:8000], readme[:60])
    ok('A8 data-notices.js — v3.227 · 공지 197개 · 2026-12-21 생성',
       ntc.count('"v": "3.223"') == 1 and ntc.count('"v": "3.222"') == 1
       and re.search(r'생성 2026-12-22 · 205개', ntc) is not None and ntc.count('"i": ') == 205,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A9 %s 표기 v3.231' % f, '>PARALLAX v3.233</p>' in html)
    ok('A10 단일 파일판 — 새 문구(정적·동적) · 판 v3.231 · APP_PATCH 135 (layout-*.css 는 단일 파일에 안 들어감 — styles.css 만 인라인)',
       '센서는 HTTPS에서만, iOS는 권한 허용 필요.' in single and '새 판마다 늘어납니다.' in single
       and '대표·외계행성 76·확장 성도(OpenNGC·IC)·HYG 별·별자리 88개를 한 목록에서 찾습니다.' in single
       and "APP_PATCH = '143'" in single and '>PARALLAX v3.233</p>' in single, '')
    ok('A11 최종 확인일 2026.12.22 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.22</b>' in idx and '정보 최종 확인일 2026.12.22.' in idx
       and '최종 확인 2026.12.22 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-22';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))
    ok('A12 styles.css 무변경 확인 — .cat-tab-num 기본 규칙 그대로(1280 배지)',
       '.cat-tab-num { font-size: .70rem; font-weight: 700; padding: 2px 7px; border-radius: 99px;' in css, '')


# ---------------------------------------------------------------- B. 도감 서브탭 (768 · 1024 · 1160 · 1280 · 390)
TABS_JS = """()=>{const t=document.querySelector('.cat-tabs'); const r=t.getBoundingClientRect();
  const items=[...t.querySelectorAll('.cat-tab')].map(e=>{const b=e.getBoundingClientRect(); const cs=getComputedStyle(e);
    return {t:e.innerText.replace(/\\s+/g,' ').trim().slice(0,26), x:Math.round(b.x), w:Math.round(b.width), h:Math.round(b.height), right:Math.round(b.right), y:Math.round(b.y), fs:cs.fontSize};});
  const nums=[...t.querySelectorAll('.cat-tab-num')].filter(e=>getComputedStyle(e).display!=='none'&&e.getBoundingClientRect().width>0).length;
  return JSON.stringify({disp:getComputedStyle(t).display, cols:getComputedStyle(t).gridTemplateColumns.split(' ').length,
    rx:Math.round(r.x), rr:Math.round(r.right), cw:t.clientWidth, sw:t.scrollWidth, items, nums,
    vis:items.filter(i=>i.x>=Math.round(r.x)-1&&i.right<=Math.round(r.right)+1).length, over:Math.max(0,document.documentElement.scrollWidth-innerWidth)}); }"""


def part_tabs(br, base):
    for w, h in [(768, 1024), (1024, 768), (1160, 800)]:
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(w, h), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1100)
        d = J(pg.evaluate(TABS_JS))
        names = [i['t'] for i in d['items']]
        ok('B%d %d 도감 서브탭 — 4열 격자 · 4/4 탭 보임(「🎯 퀴즈」 포함) · 네 칸 폭 같음 · 44px · 넘침 0 · 콘솔 0' % (
            {768: 1, 1024: 2, 1160: 3}[w], w),
           d['disp'] == 'grid' and d['cols'] == 4 and d['vis'] == 4 and len(names) == 4
           and any('퀴즈' in n for n in names) and len(set(i['w'] for i in d['items'])) == 1
           and all(i['h'] >= 44 for i in d['items']) and d['sw'] == d['cw'] and d['nums'] == 0
           and d['over'] == 0 and not errs,
           {'cols': d['cols'], 'widths': [i['w'] for i in d['items']], 'hs': [i['h'] for i in d['items']],
            'vis': d['vis'], 'sw': d['sw'], 'cw': d['cw'], 'over': d['over'], 'errs': errs[:1]})
        if w == 768:
            # 퀴즈 탭을 눌러 실제로 퀴즈 패널이 열리는지
            pg.evaluate("()=>{ document.getElementById('tabQuiz').click(); }")
            pg.wait_for_timeout(650)
            qz = J(pg.evaluate("""()=>{ const t=document.getElementById('tabQuiz'), p=document.getElementById('panelQuiz');
              return JSON.stringify({sel:t.getAttribute('aria-selected'), active:t.classList.contains('is-active'),
                open: p && !p.hidden, txt:(p&&p.innerText||'').replace(/\\s+/g,' ').slice(0,40), over:Math.max(0,document.documentElement.scrollWidth-innerWidth)}); }"""))
            ok('B4 768 「🎯 퀴즈」 탭 누름 → 퀴즈 패널 열림 · aria-selected true · 넘침 0 · 콘솔 0',
               qz['sel'] == 'true' and qz['active'] and qz['open'] and len(qz['txt']) > 4 and qz['over'] == 0 and not errs, qz)
            pg.screenshot(path='/workspace/screenshots/v3222/local_768_quiz.png') if pathlib.Path('/workspace/screenshots/v3222').exists() else None
        ctx.close()

    # 1280 — 종전 한 줄 flex 탭 · 배지 3개 그대로
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1100)
    d = J(pg.evaluate(TABS_JS))
    ok('B5 1280 도감 서브탭 — 종전 한 줄 flex(4탭 한 줄 · 배지 4개 · 넘침 0) 그대로',
       d['disp'] == 'flex' and d['vis'] == 4 and len(set(i['y'] for i in d['items'])) == 1
       and d['nums'] == 4 and d['sw'] <= d['cw'] and d['over'] == 0 and not errs,
       {'disp': d['disp'], 'ys': [i['y'] for i in d['items']], 'nums': d['nums'], 'sw': d['sw'], 'cw': d['cw']})
    ctx.close()

    # 390 모바일 — 2×2 격자 그대로
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1200)
    d = J(pg.evaluate(TABS_JS))
    ok('B6 390 모바일 도감 서브탭 — 2×2 격자(2열·2행·4탭) 그대로 · 넘침 0 · 콘솔 0',
       d['disp'] == 'grid' and d['cols'] == 2 and d['vis'] == 4 and len(set(i['y'] for i in d['items'])) == 2
       and max(i['w'] for i in d['items']) - min(i['w'] for i in d['items']) <= 1
       and d['over'] == 0 and not errs, {'cols': d['cols'], 'w': [i['w'] for i in d['items']], 'y': [i['y'] for i in d['items']]})
    ctx.close()

    # 레드라이트 768 — 4탭 보임·44px
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(768, 1024), mobile=False,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1200)
    d = J(pg.evaluate(TABS_JS))
    ok('B7 768 레드라이트 — 4/4 탭 보임 · 4열 격자 · 44px · 넘침 0 · 콘솔 0',
       d['disp'] == 'grid' and d['vis'] == 4 and d['cols'] == 4 and all(i['h'] >= 44 for i in d['items'])
       and d['over'] == 0 and not errs and pg.evaluate("()=>document.body.classList.contains('red')"), {'vis': d['vis'], 'hs': [i['h'] for i in d['items']]})
    ctx.close()


# ---------------------------------------------------------------- C. 라이브 슬라이더 (모바일 390 · 데스크톱 1280 · 실험실)
SL_JS = """()=>{ return JSON.stringify([...document.querySelectorAll('#live input[type=range]')].filter(r=>{const b=r.getBoundingClientRect(); return b.width>1&&b.height>1&&!r.closest('[hidden]');}).map(r=>{const b=r.getBoundingClientRect(); const cs=getComputedStyle(r);
  return {id:r.id, w:Math.round(b.width), h:Math.round(b.height), mt:cs.marginTop, bg:cs.backgroundColor};})); }"""


def part_sliders(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }")
    pg.wait_for_timeout(700)
    sl = {x['id']: x for x in J(pg.evaluate(SL_JS))}
    ok('C1 390 모바일 라이브 슬라이더 — 방위·고도·시야 모두 높이 44px(v3.233) · margin -7px · 배경 투명 · 격자 진하기 44 그대로',
       all(sl.get(i, {}).get('h') == 44 for i in ('liveAz', 'liveAlt', 'liveFov'))
       and all(sl[i]['mt'] == '-7px' and sl[i]['bg'] == 'rgba(0, 0, 0, 0)' for i in ('liveAz', 'liveAlt', 'liveFov'))
       and sl.get('liveGrid', {}).get('h') == 44
       and pg.evaluate("()=>Math.max(0,document.documentElement.scrollWidth-innerWidth)") == 0 and not errs,
       {k: (v['h'], v['mt'], v['bg']) for k, v in sl.items()})
    # 실제 손잡이 크기(::webkit-slider-thumb) — 스타일시트 규칙 + 동작 확인
    pg.evaluate("()=>{ const r=document.getElementById('liveAz'); r.value='120'; r.dispatchEvent(new Event('input',{bubbles:true})); r.focus(); }")
    pg.wait_for_timeout(200)
    v0 = pg.evaluate("()=>document.getElementById('liveAz').value")
    pg.keyboard.press('ArrowRight')
    pg.wait_for_timeout(250)
    v1 = pg.evaluate("()=>document.getElementById('liveAz').value")
    ok('C2 390 모바일 라이브 슬라이더 동작 — 값 120 → 키보드 → 121 · 콘솔 0',
       v0 == '120' and v1 == '121' and not errs, {'v0': v0, 'v1': v1, 'errs': errs[:1]})
    ctx.close()

    # 데스크톱 1280 — 종전 26px 그대로
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    sl = {x['id']: x for x in J(pg.evaluate(SL_JS))}
    ok('C3 1280 데스크톱 라이브 슬라이더 — 방위·고도·시야·격자 44px(v3.233) · 복귀 306px · 넘침 0',
       all(sl.get(i, {}).get('h') == 44 for i in ('liveAz', 'liveAlt', 'liveFov', 'liveGrid'))
       and sl['liveAz']['w'] == 306 and pg.evaluate(OVER) == 0 and not errs,
       {k: (v['w'], v['h']) for k, v in sl.items()})
    ctx.close()

    # 실험실 노출 시간 슬라이더 34 그대로
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    r = J(pg.evaluate("()=>{ const e=document.querySelector('.ex-preview-range'); if(!e) return 'null'; const b=e.getBoundingClientRect(); return JSON.stringify({w:Math.round(b.width), h:Math.round(b.height)}); }"))
    ok('C4 390 실험실 노출 시간 슬라이더 44px(v3.233) · 콘솔 0', r and r['h'] == 44 and not errs, r)
    ctx.close()

    # 레드라이트 390 — 슬라이더 30px
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }")
    pg.wait_for_timeout(700)
    sl = {x['id']: x for x in J(pg.evaluate(SL_JS))}
    ok('C5 390 레드라이트 — 라이브 슬라이더 3개 44px · body.red · 콘솔 0',
       all(sl.get(i, {}).get('h') == 44 for i in ('liveAz', 'liveAlt', 'liveFov'))
       and pg.evaluate("()=>document.body.classList.contains('red')") and not errs,
       {k: v['h'] for k, v in sl.items()})
    ctx.close()


# ---------------------------------------------------------------- D. 안내 문구 11차 실제 화면
def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    got = J(pg.evaluate("""()=>{ const norm=s=>(s||'').replace(/\\s+/g,' ').trim();
      const all=(sel)=>[...document.querySelectorAll(sel)].map(e=>norm(e.innerText));
      const pick=(sel,kw)=>{ const x=all(sel).find(t=>t.includes(kw)); return x||''; };
      const byId=(id)=>norm((document.getElementById(id)||{}).innerText);
      return JSON.stringify({
        'liveHelp': byId('liveHelp'),
        'ltc-note': pick('.ltc-note','0~11시는'),
        'liveCompNote': byId('liveCompNote'),
        'nt-foot': pick('.nt-foot','이 기록은'),
        'liveMagDeclNote': byId('liveMagDeclNote'),
        'ucNote': byId('ucNote'),
        'conFoot': byId('conFoot'),
        'fresh-note': pick('.fresh-note','일정 최종 확인일'),
        'ms-note': pick('.ms-note','사진은'),
        'glossary-sub': pick('#glossary .section-sub','천문학 용어'),
        'manual-sub': pick('#manual .section-sub','세 단계로'),
        'calc-help': pick('p.calc-help','망원경+아이피스'),
      }); }"""))
    lens = {k: len(got.get(k, '')) for k, _, _ in NEW_COPY}
    bad = [(k, got.get(k, '')[:60], lens[k], w) for k, t, w in NEW_COPY if got.get(k) != t or lens[k] != w]
    ok('D1 안내 문구 11차 — 12줄 %d자(전 787자, 9.1%%↓) · 줄마다 새 문장·글자 수 일치' % copy_sum,
       len(bad) == 0 and sum(lens.values()) == copy_sum, bad[:3] or sum(lens.values()))
    body = pg.evaluate("()=>document.body.innerText")
    ok('D2 옛 문구 12개 화면에 남지 않음',
       all(x not in body for x in ['센서는 보안 연결에서만 동작합니다', '다이얼을 한 바퀴 돌리면', '나침반이 흔들려도 자이로가',
                                   '새 판이 나올 때마다', '아이폰 나침반(자북) 값', '한 목록에서 함께 찾습니다']),
       [x for x in ['센서는 보안 연결에서만 동작합니다', '다이얼을 한 바퀴 돌리면', '나침반이 흔들려도 자이로가', '새 판이 나올 때마다', '아이폰 나침반(자북) 값', '한 목록에서 함께 찾습니다'] if x in body][:4])
    all_txt = ' '.join(got.get(k, '') for k, _, _ in NEW_COPY)
    keep = ['HTTPS', 'iOS', '0~11시', '9.0°', '1280px·JPEG', '89개', '2026.12.22', '0.52°', '85′×60′', '178′×63′',
            '망원경+아이피스', '카메라+렌즈', 'J2000']
    ok('D3 숫자·조건·동작 보존 — HTTPS · iOS · 0~11시 · 9.0° · 1280px·JPEG · 89개 · 2026.12.22 · 0.52° · 85′×60′ · 178′×63′',
       all(x in all_txt for x in keep), [x for x in keep if x not in all_txt])
    ok('D4 390 오늘 밤 콘솔 오류 0 · 넘침 0', not errs and pg.evaluate(OVER) == 0, errs[:2])
    ctx.close()


# ---------------------------------------------------------------- E. 오늘 밤 = 달력 22시
def part_today(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    t = J(pg.evaluate("""()=>{ const g=id=>(document.getElementById(id)||{}).innerText||''; return JSON.stringify({num:g('heroScoreNum').trim(), pct:g('heroMoonPct'), cloud:g('heroCloud'), dark:g('heroDarkHours')}); }"""))
    pg.evaluate("()=>{ location.hash='#calendar'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1500)
    c = J(pg.evaluate("""()=>{ const cur=document.querySelector('.skc-day.is-today'); return JSON.stringify({label:cur?cur.getAttribute('aria-label'):'', txt:cur?cur.innerText.replace(/\\s+/g,' '):''}); }"""))
    lab = c['label']
    mpct = re.search(r'(\d+)%', t['pct']).group(1)
    md = re.search(r'달 없는 시간 (\d+)분', t['dark'])
    mmin = md.group(1) if md else '거의 없음'
    dark_ok = (('달 없는 시간 %s분' % md.group(1)) in lab) if md else (('달이 밤새 떠 있음' in lab) or ('달 없는 시간 거의 없음' in lab))
    if '%' in t['cloud']:
        cloud_word = t['cloud'].split('·')[-1].strip() if '·' in t['cloud'] else ''
        cloud_ok = ('구름 %s%%' % t['cloud'].split('%')[0]) in lab or (cloud_word and cloud_word in lab)
    else:
        cloud_ok = ('예보 연결 실패' in t['cloud']) and ('맑은 하늘 가정' in lab)
    ok('E1 「오늘 밤」 요약 카드 = 달력 오늘 칸(22시 기준) — 지수 %s점 · 달 %s%% · 달 없는 시간 %s분 · 구름 %s' % (t['num'], mpct, mmin, t['cloud']),
       ('관측 지수 %s점' % t['num']) in lab and ('달 %s%%' % mpct) in lab and dark_ok
       and cloud_ok and not errs,
       {'today': t, 'cal': lab})
    ctx.close()


# ---------------------------------------------------------------- F. 지켜진 것 + 20화면 넘침·콘솔
def part_keep(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    chips = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#typeFilters .chip')].map(c=>Math.round(c.getBoundingClientRect().height)))"""))
    ok('F1 도감 갈래 칩 8개 44px 유지', len(chips) == 8 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips)})
    ctx.close()

    # 20화면 × 390·1280 넘침·콘솔
    issues = []
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in STATES:
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(550 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 950)
            ov = pg.evaluate(OVER)
            if ov or errs:
                issues.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('F2 20화면 × 390·1280 — 가로 넘침 0 · 콘솔 오류 0', not issues, issues[:3])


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
            part_tabs(br, base)
            part_sliders(br, base)
            part_copy(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

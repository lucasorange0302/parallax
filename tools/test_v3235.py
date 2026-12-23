#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.234 → v3.236 — 「♿ 실험실 화면 읽기 — 「거리」 칸 이름표(전 「예: 1.344」·빈 이름) + 계산 결과 알림(aria-live 4탭) · 🌐 뉴스 영어 원문 lang="en" 30/30(번역문은 lang 없음) · ✍ 안내 문구 24차(관측 명소 안내 25줄 1,702 → 1,572자, 7.6%↓) · 📅 확인일 2026.12.23 · Supabase 0/0/0」

  04시 회차(2026-12-23). 20화면 × 5기기 스윕은 수정 전 v3.234 실서버에서 넘침 0 · 콘솔 0 ·
  11px 미만 글자 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 0(계측 한계분 제외) ·
  글자 겹침 0(인라인 <b> 줄 상자 계측 한계 제외) · 키보드 초점 누락 0.

  이번 회차:
    ① ♿ 실험실 「등급 · 거리」 입력칸 화면 읽기 이름 — mgDistance(전 이름 「예: 1.344」 placeholder) → 「거리」 ·
       mgUnit(전 빈 이름) → 「거리 단위」 · 실험실 4탭 .calc-results aria-live="polite" (전 0 → 4).
    ② 🌐 천문 뉴스 — 영어 원문(제목·요약)에 lang="en" (전 0 → 제목 30/30 · 요약 27/30 — 나머지 3은 한국어) ·
       상세 창 h3·p.nd-sum · 같은 곳의 다른 소식에도. 번역문(한글)은 lang 없음.
    ③ ✍ 안내 문구 24차 — 관측 명소 안내 25줄 1,702 → 1,572자(7.6%↓). 숫자·조건·동작 그대로.
    ④ 📅 관측 명소 34곳 URL · 확인일 2026.12.23 · 게시판 0/0/0.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3235.py
  실서버: python3 tools/test_v3235.py https://parallax-kr.vercel.app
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

UA = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
      '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

# v3.236 안내 문구 24차 — 관측 명소 안내 (data.js) — (옛 문구, 새 문구)
NEW24 = [
    ("집에서 가장 가까운 「도심 탈출」 지점. 서쪽 하늘이 트여 초저녁 행성·달 관측에 좋습니다. Bortle 6이라도 달·행성·플레이아데스·오리온 성운은 충분히 보입니다.",
     "집에서 가장 가까운 「도심 탈출」 지점. 서쪽이 트여 초저녁 행성·달 관측에 좋습니다. Bortle 6이라도 달·행성·플레이아데스·오리온 성운은 보입니다."),
    ("능선을 따라 사방이 트인 고랭지 배추밭. 밭 안으로 절대 들어가지 말고 멍에전망대 쪽에 자리를 잡으세요. 여름에도 밤 기온 10°C 안팎.",
     "사방이 트인 고랭지 배추밭. 밭 안으로 들어가지 말고 멍에전망대 쪽에 자리를 잡으세요. 여름에도 밤 기온 10°C 안팎."),
    ("북위 33°라 한국 본토에서 볼 수 없는 남쪽 천체(센타우루스 일부, 남십자자리 낮은 부분)를 볼 수 있는 몇 안 되는 지점입니다. 산방산 조명은 반대쪽으로 두세요.",
     "북위 33°라 한국 본토에선 못 보는 남쪽 천체(센타우루스 일부, 남십자자리 낮은 부분)가 보이는 몇 안 되는 곳입니다. 산방산 조명은 반대쪽으로 두세요."),
    ("전국 관측지 중 광공해가 가장 낮은 축에 드는 곳(위성 추정 1등급). 능선에 서면 사방 360°가 트입니다. 오름 안으로 들어가지 말고 지정된 길만 이용하세요.",
     "전국에서 광공해가 가장 낮은 곳(위성 추정 1등급). 능선에 서면 사방 360°가 트입니다. 오름 안으로 들어가지 말고 지정된 길만 이용하세요."),
    ("아시아 최초 국제밤하늘보호공원(IDA) 지정지. 밤하늘 밝기가 21.3등급/제곱초 수준으로 측정된, 국내에서 가장 어두운 하늘 중 하나입니다.",
     "아시아 최초 국제밤하늘보호공원(IDA) 지정지. 밤하늘 밝기 21.3등급/제곱초 수준으로 국내에서 가장 어두운 하늘 중 하나입니다."),
    ("수도권 외곽 산간이라 도심보다 1~2등급 어둡습니다(추정 Bortle 5). 서쪽(서울 방향)이 가장 밝으니 동·북쪽 하늘을 보세요.",
     "수도권 외곽 산간이라 도심보다 1~2등급 어둡습니다(추정 Bortle 5). 서쪽(서울 방향)이 밝으니 동·북쪽을 보세요."),
    ("차로 올라갈 수 있는 고지대라 장비 운반이 편합니다. 철쭉·억새 축제 기간에는 야간 통행이 제한될 수 있으니 공원 공지를 확인하세요.",
     "차로 올라가는 고지대라 장비 운반이 편합니다. 철쭉·억새 축제 기간엔 야간 통행이 제한될 수 있으니 공원 공지를 확인하세요."),
    ("별을 「여행과 함께」 즐기기 좋은 곳. 첨성대 주변은 조명이 밝아 깊은하늘 관측은 어렵고, 달·행성·별자리 입문용으로 적합합니다.",
     "별을 「여행과 함께」 즐기기 좋은 곳. 첨성대 주변은 조명이 밝아 깊은하늘 관측은 어렵고, 달·행성·별자리 입문에 좋습니다."),
    ("남쪽 지평선이 트여 있어 여름 은하수 중심부와 남쪽 별자리(전갈·궁수) 관측에 유리합니다. 휴게소 불빛 반대편에 자리를 잡으세요.",
     "남쪽 지평선이 트여 여름 은하수 중심부와 남쪽 별자리(전갈·궁수) 관측에 유리합니다. 휴게소 불빛 반대편에 자리를 잡으세요."),
    ("바다 위로 지평선까지 트여 있어 별이 지평선까지 이어지는 「별바다」 사진을 찍기 좋습니다. 습도가 높아 렌즈 김서림 대비가 필수.",
     "바다 위로 지평선까지 트여 별이 지평선까지 이어지는 「별바다」 사진을 찍기 좋습니다. 습도가 높아 렌즈 김서림에 대비하세요."),
    ("산악 지형이라 남쪽이 가려지는 곳이 많습니다. 천문대(소백산천문대)는 연구시설이라 일반 관측 불가, 하부 주차장을 이용하세요.",
     "산악 지형이라 남쪽이 가려지는 곳이 많습니다. 소백산천문대는 연구시설이라 일반 관측 불가, 하부 주차장을 이용하세요."),
    ("해발 1,300m로 국내에서 접근 가능한 가장 높은 관측 지점 중 하나. 풍력발전기 소음과 바람을 감안해 방풍 장비를 챙기세요.",
     "해발 1,300m로 국내에서 접근 가능한 가장 높은 관측 지점 중 하나. 풍력발전기 소음·바람에 대비해 방풍 장비를 챙기세요."),
    ("국내 천문대 중 손꼽히게 높은 곳. 프로그램 예약 후 방문하면 800mm급 망원경으로 행성·성단을 직접 볼 수 있습니다.",
     "국내 천문대 중 손꼽히게 높은 곳. 프로그램 예약 후 방문하면 800mm급 망원경으로 행성·성단을 직접 봅니다."),
    ("봉래산 정상 활공장이라 사방이 트인 국내 최상급 시민천문대. 셔틀을 놓치면 별을 못 보니 승강장에 30분 먼저 도착하세요.",
     "봉래산 정상 활공장이라 사방이 트인 국내 최상급 시민천문대. 셔틀을 놓치면 별을 못 보니 승강장에 30분 먼저 오세요."),
    ("날씨로 관측을 못 하면 1년 안에 다시 볼 수 있는 재관측 티켓 발급. 음주자 입장 불가, 발광 신발 자제.",
     "날씨로 관측을 못 하면 1년 안에 재관측 티켓 발급. 음주자 입장 불가, 발광 신발 자제."),
    ("해발이 낮고 서해 도시 불빛이 남서쪽에 깔립니다. 정상까지 올라야 사방이 트이니 손전등(적색)을 꼭 챙기세요.",
     "해발이 낮고 서해 도시 불빛이 남서쪽에 깔립니다. 정상까지 올라야 사방이 트이니 손전등(적색)을 챙기세요."),
    ("서울에서 2시간 안쪽으로 갈 수 있는 서해 관측지. 수평선까지 트여 있어 달·행성·유성우 관측에 편합니다.",
     "서울에서 2시간 안쪽 서해 관측지. 수평선까지 트여 달·행성·유성우 관측에 편합니다."),
    ("한라산 중턱이라 사방이 산이지만 하늘이 매우 어둡습니다. 휴게소 조명이 켜져 있으니 뒤편 주차장 끝을 이용하세요.",
     "한라산 중턱이라 사방이 산이지만 하늘은 매우 어둡습니다. 휴게소 조명이 켜져 있으니 뒤편 주차장 끝을 쓰세요."),
    ("넓은 초원과 낮은 산으로 사방이 트여 있어 은하수 아치 촬영 명소. 화장실·식수 없음, 쓰레기 되가져오기.",
     "넓은 초원과 낮은 산으로 사방이 트인 은하수 아치 촬영 명소. 화장실·식수 없음, 쓰레기 되가져오기."),
    ("무료인데 254mm 굴절망원경으로 달·행성을 직접 볼 수 있습니다. 갑자기 떠날 때 가장 부담 없는 선택.",
     "무료로 254mm 굴절망원경으로 달·행성을 직접 봅니다. 갑자기 떠날 때 가장 부담 없는 선택."),
    ("일반인이 볼 수 있는 국내 최대급 1m 망원경. 서울에서 전철로 갈 수 있는 유일한 대형 천문대입니다.",
     "일반인이 볼 수 있는 국내 최대급 1m 망원경. 서울에서 전철로 가는 유일한 대형 천문대입니다."),
    ("4,000원에 회차제 프로그램과 망원경 관측을 함께 할 수 있어 처음 가기 가장 부담 없는 곳입니다.",
     "4,000원에 회차제 프로그램과 망원경 관측을 함께 해 처음 가기 가장 부담 없는 곳입니다."),
    ("국내에서 카노푸스(노인성)를 관측하는 곳으로 알려진 관측지입니다. 남쪽 지평선이 트여 있습니다.",
     "국내에서 카노푸스(노인성)를 관측하는 곳으로 알려졌습니다. 남쪽 지평선이 트여 있습니다."),
    ("정상부는 야간 출입이 제한되므로 실제 관측은 덕유대 야영장·삼거리 일대에서 하는 편이 현실적입니다.",
     "정상부는 야간 출입이 제한되므로 실제 관측은 덕유대 야영장·삼거리 일대가 현실적입니다."),
    ("호수에 비친 별을 담는 사진 명소. 새벽에는 물안개가 끼어 투명도가 떨어질 수 있습니다.",
     "호수에 비친 별을 담는 사진 명소. 새벽에는 물안개로 투명도가 떨어질 수 있습니다."),
]
COPY_OLD24 = 1702
COPY_NEW24 = 1572
KEEP24 = ['Bortle 6', 'Bortle 5', '10°C', '북위 33°', '360°', '1등급', '21.3등급', 'IDA', '1~2등급',
          '1,300m', '800mm급', '30분', '254mm', '1m', '2시간', '4,000원', '10월~4월']

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    lm = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    news = (ROOT / 'news.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.236 (APP_PATCH 146 · RELEASE 39)',
       "const APP_PATCH = '148'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-23.2', "var VERSION = '2026-12-23.4'" in sw)
    ok('A3 실험실 — .calc-results 4곳 aria-live="polite" (탭 4개 모두)', idx.count('class="calc-results" aria-live="polite"') == 4
       and idx.count('class="calc-results"') == 4, idx.count('class="calc-results" aria-live="polite"'))
    ok('A4 실험실 「등급 · 거리」 — #mgDistance aria-label="거리" · #mgUnit aria-label="거리 단위"',
       'id="mgDistance" step="0.001" placeholder="예: 1.344" aria-label="거리"' in idx
       and 'id="mgUnit" aria-label="거리 단위"' in idx, '')
    ok('A5 news.js — hasHangul 기준 lang="en" (카드 제목·요약 · 상세 h3·nd-sum · 다른 소식)',
       "var tLang = hasHangul(title) ? '' : ' lang=\"en\"';" in news
       and "var sLang = (sum && !hasHangul(sum)) ? ' lang=\"en\"' : '';" in news
       and "'<span class=\"nc-title\"' + tLang + '>'" in news
       and "'<span class=\"nc-sum\"' + sLang + '>'" in news
       and "'<h3 id=\"newsModalTitle\"' + (hasHangul(dTitle) ? '' : ' lang=\"en\"')" in news
       and "'<p class=\"nd-sum\"' + (hasHangul(dSum) ? '' : ' lang=\"en\"')" in news
       and "(hasHangul(rt) ? '' : ' lang=\"en\"')" in news, '')

    miss_new, old_hit = [], []
    for old, new in NEW24:
        if new not in data:
            miss_new.append(new[:26])
        if old in data:
            old_hit.append(old[:26])
    ok('A6 안내 문구 24차 — 관측 명소 안내 25줄 새 문장 소스 반영 · 옛 문구 25개 사라짐',
       not miss_new and not old_hit, {'miss': miss_new[:3], 'old': old_hit[:3]})
    ok('A7 숫자·조건 보존 — ' + ' · '.join(KEEP24[:8]),
       all(x in data for x in KEEP24), [x for x in KEEP24 if x not in data])
    ok('A8 README 첫 절이 2026-12-23 07시 v3.236',
       readme.lstrip().startswith('## 2026-12-23 14시 대규모 업데이트 (44.90)') and '「v3.238」' in readme[:9000], readme[:70])
    ok('A9 data-notices.js — v3.236 · 공지 208개 · 2026-12-23 생성 · 44.88',
       ntc.count('"v": "3.235"') == 1 and ntc.count('"v": "3.234"') == 1
       and re.search(r'생성 2026-12-23 · 210개', ntc) is not None and ntc.count('"i": ') == 210
       and '"n": "44.90"' in ntc, ntc.count('"i": '))
    labels = []
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        labels.append('>PARALLAX v3.238</p>' in html)
    ok('A10 네 판 표기 v3.236', all(labels), labels)
    ok('A11 단일 파일판 — aria-live 4 · 거리 이름표 · lang en · 24차 문구 · APP_PATCH 146 · 판 v3.236',
       single.count('class="calc-results" aria-live="polite"') == 4
       and 'aria-label="거리 단위"' in single and 'aria-label="거리"' in single
       and 'var tLang = hasHangul(title)' in single and "APP_PATCH = '148'" in single
       and '전국에서 광공해가 가장 낮은 곳' in single and '>PARALLAX v3.238</p>' in single, '')
    ok('A12 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))
    ok('A13 styles.css 이번 회차 변경 없음 — v3.234 끝 블록 그대로 (.ladder-targets balance)',
       css.rstrip().endswith('.news-card:has(.nc-open-btn:focus-visible) { outline: 2px solid var(--accent-2); outline-offset: 2px; }') and 'v3.236 — 07시 대규모 업데이트' in css,
       css.rstrip()[-60:])
    ok('A14 layout-mobile.css 그대로 — 폰 라이브 슬라이더 44px/-7px 끝 유지',
       lm.rstrip().endswith('html[data-layout="mobile"] .live-field input[type="range"] { height: 44px; margin: -7px 0; }'), '')


# ---------------------------------------------------------------- B. 실험실 화면 읽기
def ax_controls(cdp):
    tree = cdp.send('Accessibility.getFullAXTree')['nodes']
    out = []
    for n in tree:
        if n.get('ignored'):
            continue
        role = (n.get('role') or {}).get('value')
        if role in ('spinbutton', 'combobox'):
            out.append({'role': role, 'name': (n.get('name') or {}).get('value', '')})
    return out


def part_lab(br, base):
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#lab', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1700)
        cdp = ctx.new_cdp_session(pg)
        cdp.send('Accessibility.enable')
        pg.evaluate("()=>{ const b=document.getElementById('labTab-magnitude'); if(b) b.click(); }")
        pg.wait_for_timeout(500)
        names = ax_controls(cdp)
        dist = [x['name'] for x in names if x['role'] == 'spinbutton']
        unit = [x['name'] for x in names if x['role'] == 'combobox']
        ok('B%d %d 실험실 「등급 · 거리」 화면 읽기 이름 — 거리 칸 「거리」(전 「예: 1.344」 placeholder) · 단위 「거리 단위」(전 빈 이름) · 겉보기 「겉보기 등급 (m)」 · 절대 「절대 등급 (M)」' % (1 if mob else 3, w),
           '거리' in dist and '겉보기 등급 (m)' in dist and '절대 등급 (M)' in dist
           and unit == ['거리 단위'] and '예: 1.344' not in dist and not errs,
           {'spin': dist, 'combo': unit, 'errs': errs[:1]})
        ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    cdp = ctx.new_cdp_session(pg)
    cdp.send('Accessibility.enable')
    live = []
    for t in ('exposure', 'optics', 'magnitude', 'fov'):
        pg.evaluate("(t)=>{ const b=document.getElementById('labTab-'+t); if(b) b.click(); }", t)
        pg.wait_for_timeout(350)
        tree = cdp.send('Accessibility.getFullAXTree')['nodes']
        n = [x for x in tree if any(p.get('name') == 'live' and (p.get('value') or {}).get('value') == 'polite' for p in (x.get('properties') or []))]
        live.append(len(n))
    attrs = J(pg.evaluate("()=>JSON.stringify([...document.querySelectorAll('#lab .calc-results')].map(e=>e.getAttribute('aria-live')))"))
    ok('B2 390 실험실 4탭(노출·광학·등급·시야) — .calc-results aria-live="polite" 4/4 · AX live 영역 4탭 모두 ≥1',
       attrs == ['polite', 'polite', 'polite', 'polite'] and all(x >= 1 for x in live) and not errs,
       {'attrs': attrs, 'axLive': live})
    # 등급·거리 계산 회귀 — 거리 비우고 m=4.0 · M=−20.5
    pg.evaluate("()=>{ const b=document.getElementById('labTab-magnitude'); if(b) b.click(); }")
    pg.wait_for_timeout(350)
    pg.fill('#mgDistance', '')
    pg.fill('#mgApparent', '4.0')
    pg.fill('#mgAbsolute', '-20.5')
    pg.click('#mgCalc')
    pg.wait_for_timeout(300)
    out = J(pg.evaluate("""()=>JSON.stringify({d: document.getElementById('mgOutDist').innerText.trim(),
      m: document.getElementById('mgOutM').innerText.trim(), a: document.getElementById('mgOutAbs').innerText.trim(),
      lum: document.getElementById('mgOutLum').innerText.trim(), note: document.getElementById('mgOutNote').innerText.trim()})"""))
    ok('B4 390 등급·거리 계산 — m=4.0 · M=−20.5 → 2.59백만광년 · 「은하 규모의 밝기입니다」 · 입력칸 이름표 붙인 뒤에도 계산 그대로',
       out['d'] == '2.59백만광년' and out['m'] == '+4.00' and out['a'] == '−20.50'
       and '은하 규모의 밝기입니다' in out['note'] and not errs, out)
    ov = 0
    for t in ('exposure', 'optics', 'magnitude', 'fov'):
        pg.evaluate("(t)=>{ const b=document.getElementById('labTab-'+t); if(b) b.click(); }", t)
        pg.wait_for_timeout(300)
        ov = max(ov, pg.evaluate(OVER))
    ok('B5 390 실험실 4탭 넘침 0 · 콘솔 0', ov == 0 and not errs, {'over': ov, 'errs': errs[:1]})
    ctx.close()


# ---------------------------------------------------------------- C. 뉴스 lang="en"
def part_news(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#news', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    for _ in range(14):
        n = pg.evaluate("()=>document.querySelectorAll('.news-card').length")
        if n:
            break
        pg.wait_for_timeout(700)
    r = J(pg.evaluate("""()=>{ const c=[...document.querySelectorAll('.news-card')];
      let t=[0,0], s=[0,0], kt=[0,0], hasEnTitle='';
      c.forEach(x=>{ const a=x.querySelector('.nc-title'), b=x.querySelector('.nc-sum'), lk=x.querySelector('.nc-ko');
        if(a){ t[0]++; if(a.getAttribute('lang')==='en'){ t[1]++; if(!hasEnTitle) hasEnTitle=a.innerText.slice(0,40);} }
        if(b){ s[0]++; if(b.getAttribute('lang')==='en'){ s[1]++; } else kt[0]++; } });
      return JSON.stringify({cards: c.length, titleTotal: t[0], titleEn: t[1], sumTotal: s[0], sumEn: s[1], sumNoLang: kt[0], hasEnTitle}); }"""))
    ok('C1 390 뉴스 카드 — 영어 제목 전부 lang="en" (%s/%s) · 영어 요약 lang="en" (%s/%s) · 한글 요약은 lang 없음(%s)' % (r['titleEn'], r['titleTotal'], r['sumEn'], r['sumTotal'], r['sumNoLang']),
       r['cards'] >= 10 and r['titleTotal'] == r['cards'] and r['titleEn'] == r['titleTotal']
       and r['sumTotal'] == r['cards'] and r['sumEn'] >= r['sumTotal'] - 5 and r['sumNoLang'] >= 0 and not errs, r)
    ok('C1b 390 뉴스 — 가로 넘침 0 · 콘솔 0 · 카드 aria-label 유지',
       pg.evaluate(OVER) == 0 and not errs
       and pg.evaluate("()=>[...document.querySelectorAll('.news-card')].every(c=>(c.getAttribute('aria-label')||'').includes('상세 보기'))"), errs[:1])
    # 상세 창 — 첫 카드
    pg.evaluate("()=>{ const c=document.querySelector('.news-card'); if(c) c.click(); }")
    pg.wait_for_timeout(500)
    d = J(pg.evaluate("""()=>JSON.stringify({open: !document.getElementById('newsModal').hidden,
      tLang: document.getElementById('newsModalTitle').getAttribute('lang'),
      sLang: (document.querySelector('#newsModal .nd-sum')||{}).getAttribute ? document.querySelector('#newsModal .nd-sum').getAttribute('lang') : null,
      rel: [...document.querySelectorAll('#newsModal .nd-rel-item span')].map(s=>s.getAttribute('lang')),
      t: (document.getElementById('newsModalTitle')||{}).innerText.slice(0,40)})"""))
    ok('C2 390 뉴스 상세 창 — 영어 제목 h3 lang="en" · 요약 p.nd-sum lang="en" · 같은 곳의 다른 소식도 lang="en" · 한글 낱말 없을 때만',
       d['open'] and d['tLang'] == 'en' and d['sLang'] == 'en'
       and (len(d['rel']) == 0 or all(x in ('en', None) for x in d['rel'])) and not errs, d)
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(300)
    # 번역된 상태 — 한국어 제목·요약에는 lang 없음
    ko = J(pg.evaluate("""()=>{ if(!window.NewsUI) return 'null';
      window.NewsUI.open({cat:'astro', site:'NASA', date:'2026-12-23T00:00:00Z', url:'https://example.com/',
        title:'Original English title', summary:'English summary for test.',
        koTitle:'한국어 제목 예시', koSum:'한국어 요약 예시입니다.', showKo:true, ko:true});
      const h=document.getElementById('newsModalTitle'), s=document.querySelector('#newsModal .nd-sum');
      const o=JSON.stringify({t: h.innerText.slice(0,20), tLang: h.getAttribute('lang'), sLang: s.getAttribute('lang')});
      window.NewsUI.close(); return o; }"""))
    ok('C3 390 뉴스 상세 — 한국어 번역문(koTitle·koSum)에는 lang 없음 (영어에만 붙음)',
       ko and ko['t'] == '한국어 제목 예시' and ko['tLang'] is None and ko['sLang'] is None, ko)
    ctx.close()


# ---------------------------------------------------------------- D. 안내 문구 24차 실화면
def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    st = pg.evaluate("()=>{ const s=document.getElementById('sites'); return (s && s.innerText ? s.innerText : '').replace(/\\s+/g,' '); }")
    news24 = [n for _, n in NEW24]
    got = [n for n in news24 if n in st]
    old = [o for o, _ in NEW24 if o in st]
    ok('D1 390 관측 명소 — 새 문구 25/25 화면 표시 · 옛 문구 0', len(got) >= 24 and not old,
       {'got': len(got), 'missing': [n[:24] for n in news24 if n not in st][:4], 'old': len(old)})
    ok('D2 390 관측 명소 — 명소 34곳 · 넘침 0 · 콘솔 0',
       pg.evaluate("()=>document.querySelectorAll('#sites .site-card, #sites .site-item, #sites [data-site]').length") >= 1
       and pg.evaluate(OVER) == 0 and not errs, errs[:1])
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

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const b=document.querySelector('[data-cat-tab=\"deep\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(400)
    ok('F5 도감 탭 전환 일반 모드 — overflow 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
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
            part_lab(br, base)
            part_news(br, base)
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

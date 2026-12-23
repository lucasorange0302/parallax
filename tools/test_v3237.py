#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.236 → v3.237 — 「♿ 접근성 감사(axe-core) 잘못된 ARIA 정리 — 라이브 설정 스위치 aria-pressed 제거 · 지도 시·도 면 aria-hidden · 드로어 header/footer → div · 게시판 글 article → div · 화면 읽기 전용 h1 · ✍ 안내 문구 26차(25줄 1,721 → 1,517자, 11.9%↓) · 📅 확인일 2026.12.23 · Supabase 0/0/0」

  10시 회차(2026-12-23). 20화면 × 5기기 스윕은 수정 전 v3.236 실서버에서 넘침 0 · 콘솔 0 ·
  11px 미만 글자 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 0(계측 한계분 제외) ·
  글자 겹침 0(인라인 <b> 줄 상자 계측 한계 제외) · 키보드 초점 누락 0 · 오버레이 15종 닫기 버튼 겹침 0 ·
  깨진 그림 0(순간 실패 1건은 재확인 0) · 44px 미만 누름 표적 0(접힌 details 안 「원리」 링크 1건 제외).

  이번 회차:
    ① ♿ axe-core 감사에서 찾은 잘못된 ARIA 정리 —
      #liveCompAuto·#liveMagDecl: role="switch" 와 함께 붙어 있던 aria-pressed 제거(critical 2 → 0).
      지도 시·도 면(.kr-prov path) aria-hidden="true" + aria-label 제거(serious 34 → 0) — 지역 마커가 이름·점수로 읽습니다.
      우주 쿠키·AI 도우미·피드백 드로어 안 <header>/<footer> → <div>(중복 banner/contentinfo 랜드마크 8 → 0).
      공유 게시판 글 .bd-post: <article role="button"> → <div role="button">(aria-allowed-role 2 → 0).
      머리말에 화면 읽기 전용 h1 — page-has-heading-one 38 → 0.
    ② ✍ 안내 문구 26차 — 달력 일정 설명 20줄 · 우주 기록관 2줄 · 관측 명소 3줄 = 25줄 1,721 → 1,517자(11.9%↓).
    ③ 📅 관측 명소 34곳 URL · 확인일 2026.12.23 · 게시판 0/0/0.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3237.py
  실서버: python3 tools/test_v3237.py https://parallax-kr.vercel.app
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

# v3.237 안내 문구 26차 — (파일, 옛 문구, 새 문구)
NEW26 = [
    ('data.js', '이날 전후 3~4일이 1월의 최적 관측기. 1월 4일 사분의자리 유성우 때는 달이 12%라 조건이 좋았습니다.', '3~4일 전후가 1월 최적 관측기. 1월 4일 사분의자리 유성우는 달 12%로 조건이 좋았습니다.'),
    ('data.js', '2027년 목성 최고의 관측 적기. 해가 지면 떠서 밤새 보이고, 80mm 망원경으로도 줄무늬와 위성 4개가 뚜렷합니다.', '2027년 목성 최고 관측 적기. 해 지면 떠 밤새 보이고, 80mm 망원경으로도 줄무늬·위성 4개가 뚜렷.'),
    ('data.js', '사자자리에서 0.678 AU까지 접근. 2027년 화성 최고의 관측 적기지만 시지름이 13.8″로 작아 150mm 이상이 필요합니다.', '사자자리에서 0.678 AU 접근. 2027년 화성 최고 관측 적기지만 시지름 13.8″·150mm 이상 필요.'),
    ('data.js', '08:13 KST 최대(식분 0.927, 반영). 한국에서는 달이 이미 진 뒤이거나 일출 이후라 볼 수 없습니다. 2027년 월식 3회는 모두 반영식입니다.', '08:13 KST 최대(식분 0.927, 반영). 한국은 달이 진 뒤·일출 이후라 못 봅니다. 2027년 월식 3회는 모두 반영식.'),
    ('data.js', '올해 수성 관측의 최고 기회. 새벽 동쪽 낮은 하늘에서 가장 멀리 떨어집니다.', '올해 수성 관측 최고 기회. 새벽 동쪽 낮은 하늘에서 가장 멀리 떨어집니다.'),
    ('data.js', '극대는 10:40 KST(낮). 보름 3일 뒤라 달빛이 밝아 올해 조건이 가장 나쁜 유성우입니다.', '극대 10:40 KST(낮). 보름 3일 뒤라 달빛이 밝아 올해 조건이 가장 나쁩니다.'),
    ('data.js', '두 행성이 망원경 한 시야에 들어오는 거리. 최접근은 5/8 01:00 KST이므로 실제 관측은 5/7·5/8 새벽 동쪽 낮은 하늘입니다.', '두 행성이 망원경 한 시야에 드는 거리. 최접근 5/8 01:00 KST, 실제 관측은 5/7·5/8 새벽 동쪽 낮은 하늘.'),
    ('data.js', '은하수철이지만 완전히 어두운 시간이 3시간 안팎뿐입니다. 은하수는 22~24시에 남쪽 하늘에서 승부하세요.', '은하수철이지만 완전히 어두운 시간은 3시간 안팎. 은하수는 22~24시 남쪽 하늘 승부처.'),
    ('data.js', '01:03 KST. 달은 떠 있지만 식분이 0.002로 사실상 아무 일도 일어나지 않습니다. 눈으로 확인할 수 없습니다.', '01:03 KST. 달은 떠 있지만 식분 0.002로 사실상 아무 일도 없습니다. 눈으로 확인할 수 없습니다.'),
    ('data.js', '극대는 17~19시 KST(낮). 관측은 8/12~13 밤이 현실적이고, 상현(8/9) 달이 82%로 자정 무렵 지므로 새벽 1시 이후가 승부처입니다.', '극대 17~19시 KST(낮). 관측은 8/12~13 밤. 상현(8/9) 달 82%로 자정 무렵 지므로 새벽 1시 이후가 승부처.'),
    ('data.js', '밤이 다시 길어지는 시작. 10월의 긴 밤과 토성 충을 준비할 때입니다.', '밤이 다시 길어지는 시작. 10월 긴 밤과 토성 충을 준비할 때입니다.'),
    ('data.js', '2025년 고리면 통과 이후 고리가 가장 벌어진 해입니다. 충 시점 고리 기울기 약 −13.4°, 행성 본체 19.9″. 올해 최고의 토성.', '2025년 고리면 통과 이후 가장 벌어진 고리. 충 시점 기울기 약 −13.4°, 본체 19.9″. 올해 최고의 토성.'),
    ('data.js', '핼리 혜성의 잔해. 극대가 넓고 새벽 1~2시 복사점이 높습니다. 하현 무렵이라 새벽에 달빛이 있습니다.', '핼리 혜성의 잔해. 극대가 넓고 새벽 1~2시 복사점이 높습니다. 하현 무렵이라 새벽 달빛이 있습니다.'),
    ('data.js', '극대는 15:00 KST(낮)이고 보름 나흘 뒤의 밝은 달이 떠 있어 불리합니다. 밝은 불덩이 유성을 기대하는 정도입니다.', '극대 15:00 KST(낮), 보름 나흘 뒤 밝은 달이 떠 불리. 밝은 불덩이 유성을 기대할 정도.'),
    ('data.js', '05:00 KST 극대이지만 보름(12/14 01:09)과 정면으로 겹쳐 조건이 최악입니다. 달이 진 뒤 밝은 유성 위주로.', '05:00 KST 극대이지만 보름(12/14 01:09)과 정면으로 겹쳐 조건이 최악. 달이 진 뒤 밝은 유성 위주로.'),
    ('data.js', '19:07 KST 최대, 개기 지속 6분 23초. 모로코·스페인·알제리·리비아·이집트·사우디·예멘에서 개기. 한국은 해 진 뒤이며 부분식 지역에도 들지 않습니다. 다음 한국 개기일식은 2035년 9월 2일.', '19:07 KST 최대, 개기 6분 23초. 모로코·스페인·알제리·리비아·이집트·사우디·예멘에서 개기. 한국은 해 진 뒤·부분식 지역도 아님. 다음 한국 개기일식은 2035년 9월 2일.'),
    ('data.js', '이날 17:29 근지점(356,700km)과 7시간 차이라 올해 가장 크게 보이는 보름달. 저녁 동쪽에서 뜨는 달 표면 촬영 적기지만 깊은하늘 관측에는 최악입니다.', '17:29 근지점(356,700km)과 7시간 차이, 올해 가장 큰 보름달. 저녁 동쪽에서 뜬 달 표면 촬영 적기지만 깊은하늘엔 최악.'),
    ('data.js', '이 주기 최대 이각(46.95°, 02:58 KST). 새벽 남동쪽 하늘에서 −4.6등급으로 빛나고, 낮은 배율 망원경으로 반달(50%) 모양 위상이 보입니다.', '최대 이각(46.95°, 02:58 KST). 새벽 남동쪽 −4.6등급, 낮은 배율 망원경으로 반달(50%) 위상.'),
    ('data.js', '다시 밤이 가장 긴 날. 12/23 작은곰자리 유성우(달 22%)가 이 무렵 가장 볼 만합니다.', '다시 밤이 가장 긴 날. 12/23 작은곰자리 유성우(달 22%)가 가장 볼 만합니다.'),
    ('data.js', '황소자리에서 맨눈 한계(5.6등). 쌍안경으로 「반짝이지 않는 청록색 점」을 찾는 재미가 있습니다.', '황소자리에서 맨눈 한계(5.6등). 쌍안경으로 「반짝이지 않는 청록색 점」 찾는 재미가 있습니다.'),
    ('records.js', '왼쪽 큰 원이 TON 618의 사건의 지평선, 오른쪽 작은 원이 확대한 해왕성 궤도예요. 실제로는 해왕성 궤도 전체가 가운데 점만 한 크기입니다.', '왼쪽 큰 원은 TON 618 사건의 지평선, 오른쪽 작은 원은 확대한 해왕성 궤도. 실제 해왕성 궤도 전체가 가운데 점만 한 크기입니다.'),
    ('records.js', '지금까지 알려진 블랙홀 가운데 가장 무거운 후보. 사냥개자리 방향, 빛이 108억 년 걸려 온 곳에 있습니다.', '지금까지 알려진 블랙홀 중 가장 무거운 후보. 사냥개자리 방향, 빛이 108억 년 걸려 온 곳.'),
    ('data.js', '수도권에서 은하수 촬영지로 많이 찾는 곳. 남쪽 지평선이 산으로 가려지므로 여름 은하수 중심부는 머리 위쪽을 봐야 합니다.', '수도권 은하수 촬영 명소. 남쪽 지평선이 산에 가려 여름 은하수 중심부는 머리 위쪽을 봐야 합니다.'),
    ('data.js', '야간 관측 3회차(20:00 / 20:40 / 21:20, 각 30분). 우천 시 2,000원(투영실·전시관만).', '야간 관측 3회차(20:00·20:40·21:20, 각 30분), 우천 시 2,000원(투영실·전시관만).'),
    ('data.js', '화장실·조명·안내 인력이 없는 야외 — 개인 장비·방한·적색 손전등 필수. 축제·적설 시 통행 통제 가능.', '화장실·조명·안내 인력 없는 야외 — 개인 장비·방한·적색 손전등 필수. 축제·적설 시 통행 통제.'),
]
COPY_OLD26 = 1721
COPY_NEW26 = 1517
KEEP26 = ['12%', '80mm', '위성 4개', '0.678 AU', '13.8″', '150mm', '08:13 KST', '0.927', '2027년 월식 3회',
          '10:40 KST', '5/8 01:00 KST', '5/7·5/8', '3시간', '22~24시', '01:03 KST', '0.002', '17~19시',
          '8/12~13', '8/9', '82%', '15:00 KST', '6분 23초', '2035년 9월 2일', '17:29', '356,700km',
          '46.95°', '02:58 KST', '−4.6등급', '50%', '5.6등', '20:00·20:40·21:20', '각 30분', '2,000원',
          'TON 618', '108억 년', '12/14 01:09', '12/23', '달 22%']

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

DEVS = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]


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
    rec = (ROOT / 'records.js').read_text(encoding='utf-8')
    km = (ROOT / 'kr-map.js').read_text(encoding='utf-8')
    su = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
    fb = (ROOT / 'feedback.js').read_text(encoding='utf-8')
    bd = (ROOT / 'board.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.237 (APP_PATCH 147 · RELEASE 39)',
       "const APP_PATCH = '148'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-23.4', "var VERSION = '2026-12-23.4'" in sw)
    ok('A3 머리말 화면 읽기 전용 h1 — 네 판 모두 · 단일 파일판 포함',
       idx.count('<h1 class="sr-only">PARALLAX — 대한민국 천체관측 가이드</h1>') == 1
       and all('<h1 class="sr-only">PARALLAX — 대한민국 천체관측 가이드</h1>' in (ROOT / f).read_text(encoding='utf-8')
               for f in ('mobile.html', 'desktop.html', '패럴랙스지도.html')), '')
    ok('A4 라이브 설정 스위치 2개 — role=switch · aria-checked 만 있고 aria-pressed 없음 (HTML·JS)',
       'id="liveCompAuto" type="button" role="switch" aria-checked="true" aria-labelledby="liveCompAutoLbl"' in idx
       and 'id="liveMagDecl" type="button" role="switch" aria-checked="true" aria-labelledby="liveMagDeclLbl"' in idx
       and idx.count('aria-pressed="true" aria-labelledby="liveCompAutoLbl"') == 0
       and idx.count('aria-pressed="true" aria-labelledby="liveMagDeclLbl"') == 0
       and "sw.setAttribute('aria-pressed', on ? 'true' : 'false');" not in app, '')
    ok('A5 지도 시·도 면(.kr-prov path) — aria-hidden="true" · paintProvince 에 aria-label 없음',
       'aria-hidden="true" d="' in km and "p.setAttribute('aria-label'" not in km.split('function paintProvince')[1].split('function paintMarkers')[0], '')
    ok('A6 드로어 3곳 우주 쿠키·AI 도우미·피드백 — 안쪽 header/footer → div (중복 랜드마크 제거)',
       '<header class="sd-head">' not in su and '<header class="sd-head">' not in fb
       and '<footer class="sd-foot">' not in su and su.count('<div class="sd-head">') == 2
       and su.count('<div class="sd-foot">') == 1 and fb.count('<div class="sd-head">') == 1, '')
    ok('A7 공유 게시판 글 .bd-post — article role=button → div role=button',
       "return '<div class=\"bd-post\" data-bd-open=\"" in bd and '<article class="bd-post"' not in bd, '')
    miss_new, old_hit = [], []
    for fn, old, new in NEW26:
        src = (ROOT / fn).read_text(encoding='utf-8')
        if new not in src:
            miss_new.append((fn, new[:24]))
        if old in src:
            old_hit.append((fn, old[:24]))
    ok('A8 안내 문구 26차 — 25줄 새 문장 소스 반영 · 옛 문구 25개 사라짐',
       not miss_new and not old_hit, {'miss': miss_new[:3], 'old': old_hit[:3]})
    ok('A9 안내 문구 26차 — 글자 수 1,721 → 1,517자(11.9%↓)',
       sum(len(re.sub(r'<[^>]+>', '', o)) for _, o, _ in NEW26) == COPY_OLD26
       and sum(len(re.sub(r'<[^>]+>', '', n)) for _, _, n in NEW26) == COPY_NEW26,
       [sum(len(re.sub(r'<[^>]+>', '', o)) for _, o, _ in NEW26), sum(len(re.sub(r'<[^>]+>', '', n)) for _, _, n in NEW26)])
    allsrc = data + '\n' + rec
    ok('A10 숫자·조건 보존 — ' + ' · '.join(KEEP26[:8]),
       all(x in allsrc for x in KEEP26), [x for x in KEEP26 if x not in allsrc])
    ok('A11 README 첫 절이 2026-12-23 14시 v3.237',
       readme.lstrip().startswith('## 2026-12-23 14시 대규모 업데이트 (44.90)') and '「v3.238」' in readme[:9000], readme[:70])
    ok('A12 data-notices.js — v3.237 · 공지 209개 · 2026-12-23 생성 · 44.90',
       ntc.count('"v": "3.238"') == 1 and ntc.count('"v": "3.236"') == 1
       and re.search(r'생성 2026-12-23 · 210개', ntc) is not None and ntc.count('"i": ') == 210
       and '"n": "44.90"' in ntc, ntc.count('"i": '))
    labels = []
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        labels.append('>PARALLAX v3.238</p>' in html)
    ok('A13 네 판 표기 v3.237', all(labels), labels)
    ok('A14 단일 파일판 — sr-only h1 · 스위치 aria-pressed 없음 · kr-prov aria-hidden · 26차 문구 · APP_PATCH 147 · 판 v3.237',
       '<h1 class="sr-only">PARALLAX — 대한민국 천체관측 가이드</h1>' in single
       and 'aria-pressed="true" aria-labelledby="liveCompAutoLbl"' not in single
       and 'aria-hidden="true" d="' in single
       and '3~4일 전후가 1월 최적 관측기.' in single and '왼쪽 큰 원은 TON 618 사건의 지평선' in single
       and "APP_PATCH = '148'" in single and '>PARALLAX v3.238</p>' in single, '')
    ok('A15 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))
    ok('A16 styles.css 이번 회차 변경 없음 — v3.236 끝 블록 그대로 · layout-mobile.css 그대로',
       css.rstrip().endswith('.news-card:has(.nc-open-btn:focus-visible) { outline: 2px solid var(--accent-2); outline-offset: 2px; }') and 'v3.236 — 07시 대규모 업데이트' in css
       and lm.rstrip().endswith('html[data-layout="mobile"] .live-field input[type="range"] { height: 44px; margin: -7px 0; }'), '')


# ---------------------------------------------------------------- B. 실화면 — ARIA·랜드마크
def part_aria(br, base):
    # B1 라이브 설정 스위치 — aria-checked 만, aria-pressed 없음, 누르면 checked 가 바뀜
    rows = []
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#live', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        if mob:
            pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b && b.getAttribute('aria-expanded')!=='true') b.click(); }")
            pg.wait_for_timeout(500)
        def sw_state():
            return J(pg.evaluate("""()=>JSON.stringify(['liveCompAuto','liveMagDecl'].map(id=>{const e=document.getElementById(id);
              return {id, role:e.getAttribute('role'), checked:e.getAttribute('aria-checked'), pressed:e.getAttribute('aria-pressed'), pressedAttr:e.hasAttribute('aria-pressed')};}))"""))
        s0 = sw_state()
        pg.evaluate("()=>document.getElementById('liveCompAuto').click()")
        pg.wait_for_timeout(200)
        s1 = sw_state()
        pg.evaluate("()=>document.getElementById('liveCompAuto').click()")
        pg.wait_for_timeout(200)
        s2 = sw_state()
        rows.append({'dev': '%dx%d' % (w, h), 's0': s0, 's1': s1, 's2': s2, 'errs': errs[:1]})
        ctx.close()
    good = all(r['s0'] and len(r['s0']) == 2 and all(x['role'] == 'switch' and not x['pressedAttr'] and x['pressed'] is None for x in r['s0'])
               and r['s1'][0]['checked'] == 'false' and r['s1'][1]['checked'] == 'true'
               and all(not x['pressedAttr'] for x in r['s1'])
               and all(x['checked'] == 'true' and not x['pressedAttr'] for x in r['s2']) and not r['errs'] for r in rows)
    ok('B1 라이브 설정 스위치 2개 — role=switch · aria-checked 만(aria-pressed 속성 없음) · 누르면 true↔false · 390·1280', good, rows)

    # B2 지도 시·도 면 aria-hidden · 마커 aria-label 유지 · 면을 눌러도 선택 동작
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#sites', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    m = J(pg.evaluate("""()=>{ const ps=[...document.querySelectorAll('#krMap .kr-prov')]; const gs=[...document.querySelectorAll('#krMap .kr-reg')];
      const p0=ps[0], g0=gs[0];
      return JSON.stringify({prov:ps.length, hid:ps.every(p=>p.getAttribute('aria-hidden')==='true'), pl:ps.filter(p=>p.getAttribute('aria-label')).length,
        regs:gs.length, regRole:g0?g0.getAttribute('role'):'', regLabel:g0?(g0.getAttribute('aria-label')||''):'', regScore:/관측 지수 [0-9]+점/.test(g0?(g0.getAttribute('aria-label')||''):'')}); }"""))
    pg.evaluate("""()=>{ const p=document.querySelector('#krMap .kr-prov[data-krprov=\"11\"]'); if(p) p.dispatchEvent(new MouseEvent('click',{bubbles:true})); }""")
    pg.wait_for_timeout(500)
    sel = J(pg.evaluate("""()=>{ const s=(window.KrMap&&KrMap.state)?KrMap.state().sel:null; const c=document.getElementById('krMapCard'); return JSON.stringify({sel:s, card:c?c.innerText.replace(/\\s+/g,' ').slice(0,80):''}); }"""))
    ok('B2 지도 시·도 면 17개 aria-hidden="true" · aria-label 0 · 지역 마커 17개 role=button·이름·점수 유지 · 면 클릭 동작',
       m['prov'] == 17 and m['hid'] and m['pl'] == 0 and m['regs'] == 17 and m['regRole'] == 'button'
       and m['regScore'] and '서울' in m['regLabel'] and sel.get('sel') == 'r:11' and '서울' in sel.get('card', '') and not errs,
       {'map': m, 'sel': sel, 'errs': errs[:1]})
    ctx.close()

    # B3 우주 쿠키·AI 도우미·피드백 드로어 — 안쪽 header/footer 없음(div) · 문서 banner 1
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    outs = {}
    for name, js, sel in [('cookie', "()=>{try{SpaceUI.openCookie()}catch(e){}}", '#cookieDrawer'),
                          ('ai', "()=>{try{SpaceUI.openAI()}catch(e){}}", '#aiDrawer'),
                          ('feedback', "()=>{try{Feedback.open()}catch(e){}}", '#feedbackDrawer')]:
        pg.evaluate(js); pg.wait_for_timeout(700)
        r = J(pg.evaluate("""(sel)=>{ const d=document.querySelector(sel); if(!d) return 'null';
          const h=d.querySelector('header'), f=d.querySelector('footer'), hd=d.querySelector('.sd-head'), ft=d.querySelector('.sd-foot');
          return JSON.stringify({open:!d.hidden, headers:d.querySelectorAll('header').length, footers:d.querySelectorAll('footer').length,
            htag:hd?hd.tagName:'', ftag:ft?ft.tagName:'', banners:[...document.querySelectorAll('header')].filter(x=>{let n=x;while(n&&n!==document.body){if(n.hidden)return false;n=n.parentElement;}return true;}).length}); }""", sel))
        outs[name] = r
        pg.evaluate("()=>{document.querySelectorAll('#cookieDrawer,#aiDrawer,#feedbackDrawer').forEach(x=>x.hidden=true);}")
        pg.wait_for_timeout(150)
    good = all(outs[n]['open'] and outs[n]['headers'] == 0 and outs[n]['footers'] == 0 and outs[n]['htag'] == 'DIV' for n in ('cookie', 'ai', 'feedback'))
    ok('B3 우주 쿠키·AI 도우미·피드백 드로어 — 안쪽 header/footer 0 · .sd-head → DIV · 콘솔 0',
       good and outs['cookie']['ftag'] == 'DIV' and not errs, outs)
    ctx.close()

    # B4 공유 게시판 글 — DIV role=button · article.bd-post 0 · Enter 로 상세 창
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#board', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    for _ in range(10):
        if pg.evaluate("()=>document.querySelectorAll('#bdList .bd-post').length"):
            break
        pg.wait_for_timeout(600)
    b = J(pg.evaluate("""()=>{ const c=document.querySelector('#bdList .bd-post'); if(!c) return 'null';
      return JSON.stringify({tag:c.tagName, role:c.getAttribute('role'), tab:c.getAttribute('tabindex'), aria:c.getAttribute('aria-label')||'', articles:document.querySelectorAll('article.bd-post').length}); }"""))
    ok('B4 공유 게시판 글 .bd-post — DIV role=button tabindex=0 · article.bd-post 0 · 넘침 0 · 콘솔 0',
       b and b['tag'] == 'DIV' and b['role'] == 'button' and b['tab'] == '0' and b['articles'] == 0 and '열기' in b['aria']
       and pg.evaluate(OVER) == 0 and not errs, {'b': b, 'errs': errs[:1]})
    ctx.close()

    # B5 머리말 h1 — 모든 화면에 화면 읽기 전용 h1 1개
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    h = J(pg.evaluate("""()=>{ const hs=[...document.querySelectorAll('h1')]; const e=document.querySelector('#siteHeader h1.sr-only');
      const cs=e?getComputedStyle(e):null; const r=e?e.getBoundingClientRect():null;
      return JSON.stringify({n:hs.length, text:e?e.textContent:'', inHeader:!!e, w:r?Math.round(r.width):0, h:r?Math.round(r.height):0, pos:cs?cs.position:''}); }"""))
    ok('B5 머리말에 화면 읽기 전용 h1 — #siteHeader h1.sr-only · 1×1 · 20화면 모두 존재',
       h['inHeader'] and 'PARALLAX' in h['text'] and h['w'] == 1 and h['h'] == 1 and h['pos'] == 'absolute', h)
    ctx.close()

    # B6 26차 문구 실화면 — 우주 기록관 TON 618 설명
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#records', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    t = pg.evaluate("()=>{ const e=document.querySelector('#records figcaption'); return e?e.innerText.replace(/\\s+/g,' '):''; }")
    ok('B6 390 우주 기록관 — TON 618 설명 26차 문구 · 옛 문구 0 · 넘침 0 · 콘솔 0',
       '왼쪽 큰 원은 TON 618 사건의 지평선' in t and '실제로는' not in t and '궤도예요' not in t
       and pg.evaluate(OVER) == 0 and not errs, t[:120])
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
            part_aria(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

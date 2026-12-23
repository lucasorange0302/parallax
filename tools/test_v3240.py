#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.239 → v3.240 — 「🎚 시각별 관측 지수 띠 조작감·초점 마감 — 「밤 전체로」 69×22 → 73×44px 누름 면 · 누른 뒤 초점 BODY → 띠 기준 칸 복귀 · 📏 390 관측 지수 근거 줄 2줄 → 1줄(시각 고를 때 18px 점프 0) · ✍ 안내 문구 29차 다듬기(10줄 559 → 505자, 9.7%↓) · 📅 확인일 2026.12.23 · Supabase 0/0/0」

  18시 회차(2026-12-23). 20화면 × 5기기 스윕은 수정 전 v3.239 실서버에서 넘침 0 · 콘솔 0 · 11px 미만 글자 0 ·
  대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 2(숨은 라이브 section-head 계측 한계) ·
  글자 겹침 23(인라인 <b> 줄 상자 계측 한계) · 초점 누락 28(공지 카드 제목 버튼은 테두리가 부모 카드에 그려짐 — B6 확인) ·
  44px 미만 누름 표적 0(접힌 details 안 「원리」 링크 1건은 펼치면 43.7×44 · 4방향 hit44 통과) · 깨진 그림 0(뉴스 이미지 onerror 숨김 제외) · axe 20(meta-viewport 20 고정).

  이번 회차:
    ① 🎚 「밤 전체로」(.cc-sc-all) — 시각을 고른 뒤에만 나타나 스윕이 놓치던 69×22px 알약을 73×44px 누름 면으로
       (위쪽으로만 8.5px 넘침 · 아래 지수 칸 줄은 가리지 않음 · 머리줄 높이 19.4px 그대로).
       누른 뒤 초점이 BODY 로 떨어지던 것을 띠의 기준 칸(.cc-sc[data-abs][tabindex="0"])으로 되돌립니다.
    ② 📏 390 에서 「밤 평균 구름 …% · 달 …%」 근거 줄이 두 줄(33.2px) ↔ 시각 선택 시 한 줄(15.1px)로 줄며
       카드 아래가 18px 점프하던 것 → .score-basis 좌우 -8px 로 늘 한 줄(점프 0.5px).
    ③ ✍ 안내 문구 29차 — 관측 명소 안내 10줄 559 → 505자(9.7%↓).
    ④ 📅 관측 명소 34곳 URL · 확인일 2026.12.23 · Supabase 0/0/0.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3240.py
  실서버: python3 tools/test_v3240.py https://parallax-kr.vercel.app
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

# v3.240 안내 문구 29차 — (옛 문구, 새 문구) — data.js 관측 명소 안내 10줄
NEW29 = [
    ('운영 요일 안내가 자료마다 다릅니다(공식: 화~일·월 휴관 / 일부 지도·후기: 수~일). 방문 전 전화 확인이 가장 확실합니다. 박명 시간대(하절기 18:00~19:50 / 동절기 17:00~18:50)는 관측 준비로 비어 있습니다.',
     '운영 요일 안내가 곳마다 다릅니다(공식 화~일·월 휴관 / 일부 지도·후기 수~일). 방문 전 전화 확인이 확실합니다. 박명(하절기 18:00~19:50 / 동절기 17:00~18:50)은 관측 준비로 비어 있습니다.'),
    ('국토 정중앙 표지와 캠핑장이 함께 있어 1박 2일 별보기 코스로 좋습니다.',
     '국토 정중앙 표지·캠핑장이 있어 1박 2일 별보기 코스로 좋습니다.'),
    ('600mm 반사망원경과 서해 지평선을 함께. 지자체 시설이라 3,000원입니다.',
     '600mm 반사망원경과 서해 지평선을 함께. 지자체 시설로 3,000원.'),
    ('600mm 망원경과 천체투영실을 3,000원에. 온라인 예약이 회당 40명뿐이라 주말은 미리 잡으세요.',
     '600mm 망원경·천체투영실 3,000원. 온라인 예약이 회당 40명뿐이라 주말은 미리 잡으세요.'),
    ('낮에는 곤충박물관, 밤에는 별. 아이와 함께 가는 1박 2일 코스로 좋습니다.',
     '낮엔 곤충박물관, 밤엔 별. 아이와 함께 1박 2일 코스로 좋습니다.'),
    ('예약 없이 갈 수 있는 시설형 천문대. 남쪽 하늘이 트여 여름 은하수 중심부에 유리합니다.',
     '예약 없이 가는 시설형 천문대. 남쪽 하늘이 트여 여름 은하수에 유리합니다.'),
    ('정상 보현산천문대(1.8m)는 연구시설로 일반 관람 불가 — 가족 관람은 화북면 천문과학관에서.',
     '정상 보현산천문대(1.8m)는 연구시설로 일반 관람 불가 — 관람은 화북면 천문과학관에서.'),
    ('황령산 능선에서 남쪽 바다 방향이 일부 트여 있습니다. 부산 여행 중 일정이 맞으면 좋은 선택.',
     '황령산 능선에서 남쪽 바다 쪽이 일부 트여 있습니다. 부산 여행 중이면 좋은 선택.'),
    ('제주 대표 천문 테마파크. 본토보다 4° 남아 남쪽 별자리를 조금 더 볼 수 있습니다.',
     '제주 대표 천문 테마파크. 본토보다 4° 남아 남쪽 별자리를 조금 더 봅니다.'),
    ('흐리면 관측 대신 망원경 설명·영상으로 대체. 인터넷 예약만 받습니다.',
     '흐리면 관측 대신 망원경 설명·영상. 인터넷 예약만 받습니다.'),
]
COPY_OLD29 = 559
COPY_NEW29 = 505
KEEP29 = ['화~일·월 휴관', '수~일', '18:00~19:50', '17:00~18:50', '1박 2일', '600mm', '3,000원',
          '회당 40명', '1.8m', '4°', '3일 전 100% / 1일 전 50%', '2,000원']

CSS_END = '.score-basis { margin-left: -8px; margin-right: -8px; }'
CSS_CCALL = '.cc-sc-all { display: inline-flex; align-items: center; justify-content: center; position: relative; z-index: 2; min-height: 44px; padding: 0 12px; margin: -20.6px 0 -4px 2px; align-self: center; }'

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

    ok('A1 앱 판 v3.240 (APP_PATCH 150 · RELEASE 39)',
       "const APP_PATCH = '150'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-23.6', "var VERSION = '2026-12-23.6'" in sw)
    ok('A3 styles.css v3.240 블록 — .cc-sc-all 44px·align-self center·z-index 2·margin -20.6/ -4 · .score-basis 좌우 -8px · CSS 끝',
       CSS_CCALL in css and CSS_END in css and css.rstrip().endswith(CSS_END)
       and '.cc-sc-all' in css and lm.rstrip().endswith('html[data-layout="mobile"] .live-field input[type="range"] { height: 44px; margin: -7px 0; }'), '')
    ok('A4 app.js — 「밤 전체로」 뒤 초점 복귀(.cc-sc[data-abs][tabindex="0"]) · v3.240 주석 · 엔터/스페이스 핸들러 그대로',
       "const back = chart.querySelector('.cc-sc[data-abs][tabindex=\"0\"]');" in app
       and "if (back && back.focus) back.focus({ preventScroll: true });" in app
       and '/* v3.240 — 「밤 전체로」 버튼이 사라지며 초점이 BODY 로 떨어지지 않게,' in app
       and "if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;" in app, '')
    miss_new, old_hit = [], []
    for old, new in NEW29:
        if new not in data:
            miss_new.append(new[:24])
        if old in data:
            old_hit.append(old[:24])
    ok('A5 안내 문구 29차 — 10줄 새 문장 data.js 반영 · 옛 문구 10개 사라짐',
       not miss_new and not old_hit, {'miss': miss_new[:3], 'old': old_hit[:3]})
    oldsum = sum(len(o) for o, _ in NEW29)
    newsum = sum(len(n) for _, n in NEW29)
    ok('A6 안내 문구 29차 — 글자 수 559 → 505자(9.7%↓)',
       oldsum == COPY_OLD29 and newsum == COPY_NEW29, [oldsum, newsum])
    ok('A7 숫자·조건 보존 — ' + ' · '.join(KEEP29[:8]),
       all(x in data for x in KEEP29), [x for x in KEEP29 if x not in data])
    ok('A8 README 첫 절이 2026-12-23 18시 v3.240',
       readme.lstrip().startswith('## 2026-12-23 18시 대규모 업데이트 (44.92)') and '「v3.240」' in readme[:9000]
       and '## 2026-12-23 16시 대규모 업데이트 (44.91)' in readme, readme[:70])
    ok('A9 data-notices.js — v3.240 · 공지 212개 · 2026-12-23 생성 · 44.92',
       ntc.count('"v": "3.240"') == 1 and ntc.count('"v": "3.239"') == 1
       and re.search(r'생성 2026-12-23 · 212개', ntc) is not None and ntc.count('"i": ') == 212
       and '"n": "44.92"' in ntc, ntc.count('"i": '))
    labels = []
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        labels.append('>PARALLAX v3.240</p>' in html)
    ok('A10 네 판 표기 v3.240', all(labels), labels)
    ok('A11 단일 파일판 — v3.240 CSS(.cc-sc-all·.score-basis) · 29차 문구 · APP_PATCH 150 · 판 v3.240 · 공지 카드 .nt-open 유지',
       CSS_CCALL in single and CSS_END in single
       and '낮엔 곤충박물관, 밤엔 별.' in single and '600mm 망원경·천체투영실 3,000원.' in single
       and "APP_PATCH = '150'" in single and '>PARALLAX v3.240</p>' in single
       and '<button class="nt-open" type="button" aria-expanded="' in single, '')
    ok('A12 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))


# ---------------------------------------------------------------- B. 실화면 — 시각별 관측 지수 띠
STATE_JS = r"""() => {
  const ch = document.querySelector('#cloudChart');
  const out = {};
  const sc = [...ch.querySelectorAll('.cc-sc[data-abs]')];
  out.n = sc.length;
  const sizes = [...new Set(sc.map(e => { const r = e.getBoundingClientRect(); return Math.round(r.width*10)/10 + 'x' + Math.round(r.height); }))];
  out.sizes = sizes;
  out.picked = sc.filter(e => e.classList.contains('is-picked')).map(e => e.getAttribute('data-abs'));
  out.pressed = sc.filter(e => e.getAttribute('aria-pressed') === 'true').length;
  out.tab0 = sc.filter(e => e.getAttribute('tabindex') === '0').map(e => e.getAttribute('data-abs'));
  const head = ch.querySelector('.cc-score-head');
  const hr = head.getBoundingClientRect();
  out.headH = Math.round(hr.height * 10) / 10;
  const scores = ch.querySelector('.cc-scores');
  out.scoresTop = Math.round(scores.getBoundingClientRect().top * 10) / 10;
  out.docH = document.documentElement.scrollHeight;
  const basis = document.getElementById('heroScoreBasis');
  const br = basis.getBoundingClientRect();
  out.basisH = Math.round(br.height * 10) / 10;
  out.basisTxt = (basis.innerText || '').replace(/\s+/g, ' ').trim();
  out.heroH = Math.round(document.getElementById('heroSummary').getBoundingClientRect().height * 10) / 10;
  const all = document.getElementById('ccAllNight');
  if (all) {
    all.scrollIntoView({ block: 'center', behavior: 'instant' });
    const r = all.getBoundingClientRect();
    const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    const hit = (dx, dy) => { const e = document.elementFromPoint(cx + dx, cy + dy); return !!e && (e === all || all.contains(e)); };
    out.all = { w: Math.round(r.width), h: Math.round(r.height), txt: all.innerText.trim(),
      hit44: hit(-19, 0) && hit(19, 0) && hit(0, -19) && hit(0, 19),
      hit: { l: hit(-19, 0), r: hit(19, 0), t: hit(0, -19), b: hit(0, 19) } };
    const sc0 = document.querySelector('#cloudChart .cc-sc[data-abs]');
    if (sc0) { const sr = sc0.getBoundingClientRect(); out.allBottomGap = Math.round((sr.top - (r.top + r.height)) * 10) / 10; }
  } else out.all = null;
  const a = document.activeElement;
  out.active = a ? { tag: a.tagName, cls: String(a.className || '').slice(0, 34), abs: a.getAttribute ? a.getAttribute('data-abs') : null } : null;
  out.note = (ch.querySelector('.cc-score-note') || {}).innerText || '';
  return JSON.stringify(out);
}"""


def open_today(br, base, w=390, h=844, mob=True):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    return ctx, pg, errs


def part_cc(br, base):
    # B1 390 초기 — 「밤 전체로」 없음 · 지수 칸 24×44 · 근거 줄 한 줄(≤16) · hero 높이 H0
    ctx, pg, errs = open_today(br, base)
    s0 = J(pg.evaluate(STATE_JS))
    ok('B1 390 초기 — 「밤 전체로」 없음 · 시각별 지수 칸 24×44 · 관측 지수 근거 줄 한 줄(%.1fpx ≤ 16) · 넘침 0' % s0['basisH'],
       s0['n'] == 11 and all(x.endswith('x44') and float(x.split('x')[0]) >= 24 for x in s0['sizes']) and s0['all'] is None and s0['basisH'] <= 16
       and '밤 평균 구름' in s0['basisTxt'] and '달 100%' in s0['basisTxt']
       and pg.evaluate(OVER) == 0 and not errs,
       {'n': s0['n'], 'sizes': s0['sizes'], 'basisH': s0['basisH'], 'basis': s0['basisTxt'], 'errs': errs[:1]})

    # B2 390 시각 선택 후 — 「밤 전체로」 73×44 · 4방향 hit44 · headH ≤ 26 · 지수 칸 top 차이 ≤ 1 · docH 차이 ≤ 1 · 근거 줄 그대로
    pg.evaluate("()=>{ const b=document.querySelector('#cloudChart .cc-sc[data-abs]'); if(b) b.click(); }")
    pg.wait_for_timeout(1300)
    s1 = J(pg.evaluate(STATE_JS))
    ok('B2 390 시각 선택 후 — 「밤 전체로」 73×44 · 4방향 hit44 · headH %.1f ≤ 26 · 지수 칸 top 차이 %.1fpx ≤ 1 · docH 차이 %d · 근거 줄 %.1fpx' % (
        s1['headH'], abs(s1['scoresTop'] - s0['scoresTop']), abs(s1['docH'] - s0['docH']), s1['basisH']),
       s1['all'] and s1['all']['w'] == 73 and s1['all']['h'] == 44 and s1['all']['hit44'] and s1['all']['txt'] == '밤 전체로'
       and s1['headH'] <= 26 and abs(s1['scoresTop'] - s0['scoresTop']) <= 1 and abs(s1['docH'] - s0['docH']) <= 1
       and s1['basisH'] <= 16 and s1['pressed'] == 1 and len(s1['picked']) == 1 and s1['tab0'] == s1['picked']
       and s1.get('allBottomGap', 0) > 0 and pg.evaluate(OVER) == 0 and not errs,
       {'all': s1['all'], 'headH': s1['headH'], 'top0': s0['scoresTop'], 'top1': s1['scoresTop'],
        'doc0': s0['docH'], 'doc1': s1['docH'], 'basisH1': s1['basisH'], 'errs': errs[:1]})

    # B3 390 「밤 전체로」 클릭 후 — 선택 해제 · 초점 = 띠의 기준 칸(.cc-sc tabindex 0), BODY 아님
    pg.evaluate("()=>{ const a=document.getElementById('ccAllNight'); if(a) a.click(); }")
    pg.wait_for_timeout(1200)
    s2 = J(pg.evaluate(STATE_JS))
    ok('B3 390 「밤 전체로」 클릭 후 — 선택 해제(picked 0 · pressed 0) · 초점 BUTTON.cc-sc(tabindex 0) 로 복귀(BODY 아님) · 안내 「누르면 그 시각 기준」 복귀',
       s2['picked'] == [] and s2['pressed'] == 0 and s2['all'] is None
       and s2['active'] and s2['active']['tag'] == 'BUTTON' and 'cc-sc' in s2['active']['cls'] and s2['active']['abs'] in s2['tab0']
       and '누르면 그 시각 기준' in s2['note'] and not errs,
       {'active': s2['active'], 'tab0': s2['tab0'], 'note': s2['note'], 'errs': errs[:1]})
    ctx.close()

    # B4 390 키보드 ←→ — 고른 칸에서 옆 시각으로 옮기고 초점 유지
    ctx, pg, errs = open_today(br, base)
    pg.evaluate("()=>{ const b=document.querySelector('#cloudChart .cc-sc[data-abs]'); if(b) { b.focus(); } }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(1100)
    k1 = J(pg.evaluate(STATE_JS))
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(1100)
    k2 = J(pg.evaluate(STATE_JS))
    pg.keyboard.press('ArrowLeft'); pg.wait_for_timeout(1100)
    k3 = J(pg.evaluate(STATE_JS))
    ok('B4 390 키보드 — Enter 선택 + 초점 유지 · ArrowRight 다음 칸(+1) · ArrowLeft 제자리 · 초점은 늘 고른 칸',
       len(k1['picked']) == 1 and k1['active'] and k1['active']['abs'] == k1['picked'][0]
       and len(k2['picked']) == 1 and int(k2['picked'][0]) == int(k1['picked'][0]) + 1 and k2['active'] and k2['active']['abs'] == k2['picked'][0]
       and k3['picked'] == k1['picked'] and k3['active'] and k3['active']['abs'] == k1['picked'][0]
       and not errs, {'k1': k1['picked'], 'k2': k2['picked'], 'k3': k3['picked'], 'active2': k2['active'], 'errs': errs[:1]})
    ctx.close()

    # B5 360 — 「밤 전체로」 73×44 · 4방향 hit44 · 근거 줄 한 줄 · headH ≤ 26 · 고른 뒤 점프 ≤ 1
    ctx, pg, errs = open_today(br, base, 360, 800, True)
    t0 = J(pg.evaluate(STATE_JS))
    pg.evaluate("()=>{ const b=document.querySelector('#cloudChart .cc-sc[data-abs]'); if(b) b.click(); }")
    pg.wait_for_timeout(1300)
    t1 = J(pg.evaluate(STATE_JS))
    ok('B5 360 — 근거 줄 %.1fpx 한 줄 · 「밤 전체로」 73×44 · hit44 4방향 · headH %.1f ≤ 26 · 지수 칸 top 차이 %.1fpx ≤ 1' % (
        t0['basisH'], t1['headH'], abs(t1['scoresTop'] - t0['scoresTop'])),
       t0['basisH'] <= 16 and t1['all'] and t1['all']['w'] == 73 and t1['all']['h'] == 44 and t1['all']['hit44']
       and t1['headH'] <= 26 and abs(t1['scoresTop'] - t0['scoresTop']) <= 1
       and pg.evaluate(OVER) == 0 and not errs,
       {'basisH': t0['basisH'], 'all': t1['all'], 'headH': t1['headH'], 'top0': t0['scoresTop'], 'top1': t1['scoresTop'], 'errs': errs[:1]})
    ctx.close()

    # B6 1280 — 근거 줄 한 줄 · 「밤 전체로」 73×44 · hit44 · headH ≤ 26 · 넘침 0
    ctx, pg, errs = open_today(br, base, 1280, 800, False)
    d0 = J(pg.evaluate(STATE_JS))
    pg.evaluate("()=>{ const b=document.querySelector('#cloudChart .cc-sc[data-abs]'); if(b) b.click(); }")
    pg.wait_for_timeout(1300)
    d1 = J(pg.evaluate(STATE_JS))
    ok('B6 1280 — 근거 줄 %.1fpx 한 줄 · 「밤 전체로」 73×44 · hit44 4방향 · headH %.1f ≤ 26 · 넘침 0' % (d0['basisH'], d1['headH']),
       d0['basisH'] <= 16 and d1['all'] and d1['all']['w'] == 73 and d1['all']['h'] == 44 and d1['all']['hit44']
       and d1['headH'] <= 26 and pg.evaluate(OVER) == 0 and not errs,
       {'basisH': d0['basisH'], 'all': d1['all'], 'headH': d1['headH'], 'errs': errs[:1]})
    ctx.close()

    # B7 axe-core — 390·1280 「오늘 밤」: 390 은 meta-viewport 1 뿐 · 1280 은 위반 0
    if AXE_PATH.exists():
        axe = AXE_PATH.read_text(encoding='utf-8')
        res = {}
        for tag, w, h, mob in [('today390', 390, 844, True), ('today1280', 1280, 800, False)]:
            ctx, pg, errs = open_today(br, base, w, h, mob)
            pg.add_script_tag(content=axe)
            r = J(pg.evaluate("""async () => { const r = await axe.run(document, {resultTypes:['violations']});
              return JSON.stringify(r.violations.map(v => ({id:v.id, n:v.nodes.length}))); }"""))
            res[tag] = r
            ctx.close()
        ok('B7 axe-core — 390 「오늘 밤」은 meta-viewport 1 뿐 · 1280 「오늘 밤」은 위반 0 (새 위반 0)',
           res.get('today390') == [{'id': 'meta-viewport', 'n': 1}] and res.get('today1280') == [], res)
    else:
        ok('B7 axe-core — 도구 없음(건너뜀)', False, str(AXE_PATH))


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

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#notices', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    nt = J(pg.evaluate("""()=>{ const cs=[...document.querySelectorAll('#ntList .nt-card')];
      const mm=cs.filter(x=>x.querySelector('.nt-more')).slice(0,12).map(x=>Math.round(x.querySelector('.nt-more').getBoundingClientRect().height));
      return JSON.stringify({n:cs.length, opens:document.querySelectorAll('#ntList .nt-open').length,
        roles:cs.filter(x=>x.getAttribute('role')).length, minMore:Math.min.apply(null,mm)}); }"""))
    ok('D5 390 공지 — 카드 role 0 · .nt-open = 카드 수 · 「자세히」 높이 44px 그대로',
       nt['n'] >= 200 and nt['roles'] == 0 and nt['opens'] == nt['n'] and nt['minMore'] >= 44 and not errs,
       {'n': nt['n'], 'opens': nt['opens'], 'minMore': nt['minMore'], 'errs': errs[:1]})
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
            part_cc(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

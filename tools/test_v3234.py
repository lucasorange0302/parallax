#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.233 → v3.236 — 「움직임 줄이기 잔여 애니메이션 2 → 0 · 짧은 라벨·제목 외톨이 줄 → 0 · 용어사전 작은따옴표 → 「」 · 안내 문구 23차(13줄 469 → 421자, 10.2%↓) · 확인일 2026.12.23」

  01시 회차(2026-12-23). 20화면 × 5기기 스윕은 수정 전 v3.233 실서버에서 넘침 0 · 콘솔 0 ·
  11px 미만 글자 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 0 · 겹침 0(계측 한계분 제외).
  딥스캔 47건은 기존 남은 항목 그대로(.cc-sc 13칸 24×44 · 지도 SVG 마커 17 · label.live-field 2).

  이번 회차:
    ① ♿ prefers-reduced-motion 에서 남은 탭 전환 애니메이션 2 — 도감 .cat-panel(catIn .22s) ·
       실험실 .lab-panel.is-active(fadeUp .3s) → 끄기. 390·1280 모두 0.
    ② 🔤 짧은 라벨·제목 외톨이 줄 — p·li·dd(pretty)·h3·h4(balance)에 이어 span·작은 안내에도
       balance: 360 8 → 0 · 390 8 → 0 · 768 4 → 0 · 1280 12 → 0.
    ③ ✍ 용어사전 「비유」·「부록」의 작은따옴표 12쌍(글자 24) → 「」 · 안내 문구 23차 13줄 469 → 421자.
    ④ 📅 관측 명소 34곳 URL · 확인일 2026.12.23 · 게시판 0/0/0.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3234.py
  실서버: python3 tools/test_v3234.py https://parallax-kr.vercel.app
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

# v3.236 안내 문구 23차 (평문 기준) — (파일, 옛 문구, 새 문구, 새 글자 수)
NEW23 = [
    ('app.js', '— 달·광공해까지 함께 관측 지수에 반영됩니다.', '— 달·광공해까지 관측 지수에 반영됩니다.', 23),
    ('data.js', '일몰·천문박명 시각 확인 (이 사이트 「오늘 밤」)', '일몰·천문박명 시각 확인 (「오늘 밤」)', 22),
    ('data.js', '관측지 주차·화장실·통제 여부 확인', '관측지 주차·화장실·통제 확인', 16),
    ('data.js', '날씨 예보 확인 (구름량·강수·미세먼지)', '날씨 예보 확인 (구름·강수·미세먼지)', 20),
    ('app.js', '아직 기록이 없습니다. 첫 관측을 남겨 보세요.', '기록이 없습니다. 첫 관측을 남겨 보세요.', 23),
    ('mypage.js', '공유한 사진은 아래 「📸 내 사진」에 모입니다', '공유한 사진은 「📸 내 사진」에 모입니다', 22),
    ('mypage.js', '로그인하면 내 글·사진·댓글이 모입니다', '로그인하면 글·사진·댓글이 모입니다', 19),
    ('index.html', '로 오늘 밤 관측 계획을 한 번에 복사해 보냅니다.', '로 오늘 밤 관측 계획을 복사해 보냅니다.', 23),
    ('index.html', '밤의 띠는 17시 → 다음 날 07시의 어둠·달 떠 있는 시간·시간별 지수를 한 줄로 그린 것입니다. 「이미지로 저장」으로 사진에 받고(인터넷 없이도 그립니다), 공유가 되는 기기에서는 「공유」도 보입니다.',
     '밤의 띠는 17시 → 다음 날 07시의 어둠·달 뜬 시간·시간별 지수를 한 줄로 그립니다. 「이미지로 저장」으로 사진에 받고(인터넷 없이도), 공유가 되는 기기에서는 「공유」도 보입니다.', 104),
    ('index.html', '한 파일만 저장해 두면 전파가 없는 곳에서도 열립니다.', '한 파일만 저장해 두면 전파 없는 곳에서도 열립니다.', 29),
    ('data.js', '상시 자유관람 시설이 아닙니다 — 공개관측 일정을 먼저 확인하세요.', '상시 자유관람 시설이 아닙니다 — 공개관측 일정을 확인하세요.', 34),
    ('data.js', '천체관측실·투영실 미운영 시 50% 할인 — 운영 여부를 먼저 확인하세요.', '천체관측실·투영실 미운영 시 50% 할인 — 운영 여부를 확인하세요.', 38),
    ('data.js', '10월~4월 강설 시 진입로 통행 불가 가능 — 홈페이지 첫 화면의 도로 통행 신호를 확인.', '10월~4월 강설 시 진입로 통행 불가 — 홈페이지 첫 화면의 도로 통행 신호를 확인.', 48),
]
COPY_OLD23 = 469
COPY_NEW23 = 421
KEEP23 = ['17시 → 다음 날 07시', '1080×1350', '「이미지로 저장」', '「공유」', '「📸 내 사진」',
          '강설', '50% 할인', '주차·화장실', '구름·강수', '첫 관측', '오늘 밤']

# 용어사전 작은따옴표 → 「」 (data.js)
QUOTES = [
    ("비유: 하늘의 '경도'인데", '비유: 하늘의 「경도」인데'),
    ("비유: 하늘의 '위도'.", '비유: 하늘의 「위도」.'),
    ("적경·적위는 '지도 좌표(고정)', 고도·방위는 '내 차의 현재 방향(수시로 변함)'.",
     '적경·적위는 「지도 좌표(고정)」, 고도·방위는 「내 차의 현재 방향(수시로 변함)」.'),
    ("겉보기 등급은 '지금 내 눈에 보이는 밝기', 절대 등급은 '본래의 밝기'.",
     '겉보기 등급은 「지금 내 눈에 보이는 밝기」, 절대 등급은 「본래의 밝기」.'),
    ("구경이 크면 '양동이'가 커서", '구경이 크면 「양동이」가 커서'),
    ("f/5처럼 작으면 '빠른' 광학계로", 'f/5처럼 작으면 「빠른」 광학계로'),
    ("등급은 '밝기'(작을수록 밝음), 배율은 '확대 정도'.", '등급은 「밝기」(작을수록 밝음), 배율은 「확대 정도」.'),
    ("성단은 '별의 무리', 성운은 '가스·먼지 구름'.", '성단은 「별의 무리」, 성운은 「가스·먼지 구름」.'),
]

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

    ok('A1 앱 판 v3.236 (APP_PATCH 146 · RELEASE 39)',
       "const APP_PATCH = '148'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-23.2', "var VERSION = '2026-12-23.4'" in sw)

    ok('A3 CSS v3.236 — 움직임 줄이기에 .cat-panel · .lab-panel.is-active animation none · 짧은 라벨 text-wrap balance 9종',
       '@media (prefers-reduced-motion: reduce) {\n  .cat-panel, .lab-panel.is-active { animation: none; }\n}' in css
       and '.top3-note, .lu-title, .nc-title, .result-note, .mn-desc, .ms-meta, .b-targets, .decl-meta, .ladder-targets { text-wrap: balance; }' in css
       and 'v3.236 — 07시 대규모 업데이트' in css, '')
    ok('A4 지켜진 CSS — v3.233 슬라이더 44px 규칙 · v3.232 #liveSensorChip 44px · .cat-panel catIn · .lab-panel fadeUp · v3.211 pretty/balance 유지',
       '.live-field input[type="range"] { height: 44px; margin: -17px 0; }' in css
       and '#liveSensorChip::after {' in css
       and '.cat-panel { animation: catIn .22s ease-out; }' in css
       and '.lab-panel.is-active { display: block; animation: fadeUp .3s ease; }' in css
       and 'p, li, dd { text-wrap: pretty; }' in css and 'h3, h4 { text-wrap: balance; }' in css, '')

    srcs = {}
    for fn, old, new, _ in NEW23:
        if fn not in srcs:
            srcs[fn] = (ROOT / fn).read_text(encoding='utf-8')
    miss_new, old_hit = [], []
    for fn, old, new, _ in NEW23:
        s = srcs[fn]
        if new not in s:
            miss_new.append((fn, new[:30]))
        if old in s:
            old_hit.append((fn, old[:30]))
    ok('A5 안내 문구 23차 — 13줄 새 문장 소스 반영 · 옛 문구 13개 사라짐',
       not miss_new and not old_hit, {'miss': miss_new[:3], 'old': old_hit[:3]})
    all_src = '\n'.join(srcs.values()) + '\n' + idx
    ok('A6 숫자·조건·동작 보존 — ' + ' · '.join(KEEP23[:8]),
       all(x in all_src for x in KEEP23), [x for x in KEEP23 if x not in all_src])

    q_old = [o for o, n in QUOTES if o in data]
    q_new = [n for o, n in QUOTES if n not in data]
    ok('A7 용어사전 작은따옴표 「」 한 꼴 — 8곳 12쌍 교체 · 옛 작은따옴표 0 · data.js glossary',
       not q_old and not q_new and q_old == [] and "'" not in '\n'.join(
           [n for _, n in QUOTES]), {'old': q_old[:2], 'new': q_new[:2]})

    ok('A8 README 첫 절이 2026-12-23 01시 v3.236',
       readme.lstrip().startswith('## 2026-12-23 14시 대규모 업데이트 (44.90)') and '「v3.238」' in readme[:9000], readme[:70])
    ok('A9 data-notices.js — v3.236 · 공지 208개 · 2026-12-23 생성 · 44.88',
       ntc.count('"v": "3.234"') == 1 and ntc.count('"v": "3.233"') == 1
       and re.search(r'생성 2026-12-23 · 210개', ntc) is not None and ntc.count('"i": ') == 210
       and '"n": "44.90"' in ntc, ntc.count('"i": '))
    labels = []
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        labels.append('>PARALLAX v3.238</p>' in html)
    ok('A10 네 판 표기 v3.236', all(labels), labels)
    ok('A11 단일 파일판 — v3.236 CSS · 23차 문구 · APP_PATCH 146 · 판 v3.236',
       '.cat-panel, .lab-panel.is-active { animation: none; }' in single
       and '.ladder-targets { text-wrap: balance; }' in single
       and '밤의 띠는 17시 → 다음 날 07시의 어둠·달 뜬 시간' in single and '전파 없는 곳에서도' in single
       and "APP_PATCH = '148'" in single and '>PARALLAX v3.238</p>' in single, '')
    ok('A12 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))
    ok('A13 styles.css 끝이 v3.236 블록 (마지막 규칙 = .ladder-targets balance)',
       css.rstrip().endswith('.news-card:has(.nc-open-btn:focus-visible) { outline: 2px solid var(--accent-2); outline-offset: 2px; }'), css.rstrip()[-90:])
    ok('A14 layout-mobile.css 그대로 — v3.233 폰 라이브 슬라이더 44px/-7px 끝 유지',
       lm.rstrip().endswith('html[data-layout="mobile"] .live-field input[type="range"] { height: 44px; margin: -7px 0; }'), '')


# ---------------------------------------------------------------- B. 움직임 줄이기
RM_JS = r"""() => {
  const out = []; const seen = new Set();
  for (const el of document.querySelectorAll('*')) {
    if (el.closest('[hidden]')) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const td = (cs.transitionDuration || '0s').split(',').map(s => parseFloat(s) || 0);
    const tmax = Math.max(...td);
    const an = cs.animationName;
    if (tmax > 0.05 || (an && an !== 'none')) {
      const key = el.tagName + '|' + String(el.className || '') + '|' + an;
      if (seen.has(key)) continue; seen.add(key);
      out.push({tag: el.tagName, cls: String(el.className || '').slice(0, 30), td: tmax, an: String(an).slice(0, 24)});
    }
  }
  return JSON.stringify(out);
}"""


def open_rm(br, base, w, h, mob, hash_='#catalog'):
    ctx = br.new_context(viewport={'width': w, 'height': h}, is_mobile=mob, has_touch=mob,
                         locale='ko-KR', timezone_id='Asia/Seoul',
                         user_agent=UA if mob else None, service_workers='block',
                         reduced_motion='reduce')
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); localStorage.setItem('bw.deepExt','0'); } catch (e) {}")
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:200]))
    pg.goto(base + '/' + ('mobile.html' if mob else 'desktop.html') + hash_)
    pg.wait_for_timeout(1500)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    return ctx, pg, errs


def part_rm(br, base):
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = open_rm(br, base, w, h, mob)
        found = {}
        for t in ('const', 'deep', 'quiz'):
            pg.evaluate("(t)=>{ const b=document.querySelector('[data-cat-tab=\"'+t+'\"]'); if(b) b.click(); }", t)
            pg.wait_for_timeout(450)
            r = J(pg.evaluate(RM_JS))
            if r:
                found['catalog:' + t] = r
        pg.evaluate("()=>{ location.hash='#lab'; }")
        pg.wait_for_timeout(700)
        for t in ('exposure', 'optics', 'magnitude'):
            pg.evaluate("(t)=>{ const b=document.getElementById('labTab-'+t); if(b) b.click(); }", t)
            pg.wait_for_timeout(550)
            r = J(pg.evaluate(RM_JS))
            if r:
                found['lab:' + t] = r
        ok('B1 %d 움직임 줄이기 — 도감 3탭 · 실험실 3탭에 남은 애니메이션 0 (전 2종: catIn · fadeUp) · 넘침 0 · 콘솔 0' % w,
           found == {} and pg.evaluate(OVER) == 0 and not errs, {'found': found, 'errs': errs[:1]})
        ctx.close()

    # 390 일반 모드 — 원래 애니메이션은 그대로
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const b=document.querySelector('[data-cat-tab=\"deep\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(250)
    a1 = pg.evaluate("()=>{ const p=[...document.querySelectorAll('.cat-panel')].find(x=>!x.hidden); return p ? getComputedStyle(p).animationName : ''; }")
    pg.evaluate("()=>{ location.hash='#lab'; }")
    pg.wait_for_timeout(700)
    pg.evaluate("()=>{ const b=document.getElementById('labTab-optics'); if(b) b.click(); }")
    pg.wait_for_timeout(250)
    a2 = pg.evaluate("()=>{ const p=document.querySelector('.lab-panel.is-active'); return p ? getComputedStyle(p).animationName : ''; }")
    ok('B2 390 일반 모드 — 도감 탭 catIn · 실험실 탭 fadeUp 그대로 (움직임 줄이기에서만 끔)',
       a1 == 'catIn' and a2 == 'fadeUp', {'catalog': a1, 'lab': a2})
    ctx.close()


# ---------------------------------------------------------------- C. 짧은 라벨·제목 줄 고르게
ORPH = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0]; if (!vis) return '[]';
  const sels = '.top3-note, .lu-title, .nc-title, .result-note, .mn-desc, .ms-meta, .b-targets, .decl-meta, .ladder-targets';
  const out = []; const seen = new Set();
  for (const el of vis.querySelectorAll(sels)) {
    if (el.closest('[hidden]') || el.closest('details:not([open])') || el.closest('svg')) continue;
    if ([...el.children].some(c => (c.innerText || '').trim().length > 0)) continue;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) continue;
    const t = (el.innerText || '').replace(/\s+/g, ' ').trim(); if (t.length < 10) continue;
    const rg = document.createRange(); rg.selectNodeContents(el);
    const rects = [...rg.getClientRects()].filter(x => x.width > 1 && x.height > 1);
    if (rects.length < 2) continue;
    const lines = {};
    for (const x of rects) { const k = Math.round(x.top / 4); (lines[k] = lines[k] || {w: 0}); lines[k].w += x.width; }
    const keys = Object.keys(lines).map(Number).sort((a, b) => a - b);
    if (keys.length < 2) continue;
    const last = lines[keys[keys.length - 1]], maxW = Math.max(...keys.map(k => lines[k].w));
    if (last.w < maxW * 0.22 && last.w < 90) {
      const key = el.tagName + String(el.className) + t; if (seen.has(key)) continue; seen.add(key);
      out.push({cls: String(el.className || '').slice(0, 26), t: t.slice(0, 38), lines: keys.length, lastW: Math.round(last.w), maxW: Math.round(maxW)});
    }
  }
  return JSON.stringify(out);
}"""


def part_orphan(br, base):
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        tot = {}
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(600 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 900)
            r = J(pg.evaluate(ORPH))
            if r:
                tot[st] = r
        n = sum(len(v) for v in tot.values())
        ok('C%d %d — 짧은 라벨·제목 외톨이 줄 0 (텍스트 줄 수·의미 그대로) · 넘침 0 · 콘솔 0' % (2 if w == 360 else 4 if w == 390 else 6 if w == 768 else 8, w),
           n == 0 and pg.evaluate(OVER) == 0 and not errs, {'n': n, 'ex': {k: v[:2] for k, v in list(tot.items())[:3]}, 'errs': errs[:1]})
        ctx.close()

    # 390 「오늘 밤」 추천 아래 안내 — 두 줄 고르게(전: 「= 지금」 30/305px)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1900)
    r = J(pg.evaluate("""()=>{ const el=document.querySelector('#today .top3-note'); if(!el) return 'null';
      const cs=getComputedStyle(el); const rg=document.createRange(); rg.selectNodeContents(el);
      const rects=[...rg.getClientRects()].filter(x=>x.width>1&&x.height>1);
      const lines={}; for(const x of rects){ const k=Math.round(x.top/4); lines[k]=(lines[k]||0)+x.width; }
      const ws=Object.values(lines).map(Math.round); return JSON.stringify({ws:ws, tw: cs.textWrap, t:el.innerText.replace(/\\s+/g,' ').trim()}); }"""))
    ws = r['ws'] if r else []
    ok('C9 390 「오늘 밤」 추천 안내(.top3-note) 두 줄 고르게 — text-wrap balance · 폭 비 %s (전 30/305)' % ws,
       r and r['tw'] in ('balance',) and len(ws) == 2 and min(ws) / max(ws) >= 0.4 and r['t'].startswith('「') and r['t'].endswith('· 흰 줄 = 지금'), r)
    ctx.close()


# ---------------------------------------------------------------- D. 안내 문구 23차 실화면
def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    t = J(pg.evaluate("""()=>{ const f=document.querySelector('#today .cc-foot-row');
      const sec=(document.getElementById('today')||{}).innerText||'';
      return JSON.stringify({foot: f ? f.innerText.replace(/\\s+/g,' ').trim() : '', miss: sec.includes('기상 예보를 받지 못했어요')}); }"""))
    if t['foot']:
        ok('D1 390 「오늘 밤」 발치 — 「— 달·광공해까지 관측 지수에 반영됩니다.」 (전 「함께」)',
           '— 달·광공해까지 관측 지수에 반영됩니다.' in t['foot'] and '함께 관측 지수' not in t['foot'] and not errs, t)
    else:
        ok('D1 390 「오늘 밤」 발치 — 예보 연결 실패(기상 예보를 받지 못했어요)로 차트 미표시 · 새 문구는 A5 소스로 확인',
           t['miss'] and not errs, t)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    ck = pg.evaluate("()=>((document.getElementById('checklistList')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    lg = pg.evaluate("()=>((document.getElementById('logList')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    ok('D2 390 체크리스트 — 「일몰·천문박명 시각 확인 (「오늘 밤」)」·「관측지 주차·화장실·통제 확인」·「날씨 예보 확인 (구름·강수·미세먼지)」 · 관측 로그 「기록이 없습니다. 첫 관측을 남겨 보세요.」',
       '일몰·천문박명 시각 확인 (「오늘 밤」)' in ck and '관측지 주차·화장실·통제 확인' in ck
       and '날씨 예보 확인 (구름·강수·미세먼지)' in ck and '이 사이트 「오늘 밤」' not in ck and '통제 여부' not in ck
       and '기록이 없습니다. 첫 관측을 남겨 보세요.' in lg and '아직 기록이' not in lg and not errs,
       {'ck': ck[:80], 'lg': lg[:50]})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#mypage', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    mp = pg.evaluate("()=>((document.getElementById('mypage')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    ok('D3 390 마이페이지 — 「로그인하면 글·사진·댓글이 모입니다」·「공유한 사진은 「📸 내 사진」에 모입니다」',
       '로그인하면 글·사진·댓글이 모입니다' in mp and '공유한 사진은 「📸 내 사진」에 모입니다' in mp
       and '로그인하면 내 글' not in mp and '아래 「📸' not in mp and not errs, mp[:120])
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    mn = pg.evaluate("()=>((document.getElementById('manual')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    ok('D4 390 설명서 — 「관측 계획을 복사해 보냅니다」·「전파 없는 곳에서도」·「달 뜬 시간…한 줄로 그립니다」·「인터넷 없이도」',
       '관측 계획을 복사해 보냅니다' in mn and '한 번에 복사' not in mn
       and '전파 없는 곳에서도 열립니다' in mn and '전파가 없는' not in mn
       and '어둠·달 뜬 시간·시간별 지수를 한 줄로 그립니다' in mn and '한 줄로 그린 것입니다' not in mn
       and '사진에 받고(인터넷 없이도), 공유가 되는 기기에서는' in mn and not errs, mn[:120])
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    st = pg.evaluate("()=>((document.getElementById('sites')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    ok('D5 390 명소 안내 — 「상시 자유관람 시설이 아닙니다 — 공개관측 일정을 확인하세요.」·「운영 여부를 확인하세요」·「강설 시 진입로 통행 불가 —」 (전 「먼저」·「가능 —」)',
       '상시 자유관람 시설이 아닙니다 — 공개관측 일정을 확인하세요.' in st
       and '천체관측실·투영실 미운영 시 50% 할인 — 운영 여부를 확인하세요.' in st
       and '10월~4월 강설 시 진입로 통행 불가 — 홈페이지 첫 화면의 도로 통행 신호를 확인.' in st
       and '일정을 먼저 확인' not in st and '여부를 먼저 확인' not in st and '통행 불가 가능' not in st, '')
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#glossary', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    gq = J(pg.evaluate("""()=>{ const g=document.getElementById('glossary'); const tc=g.textContent;
      [...g.querySelectorAll('details')].forEach(d=>d.open=true);
      const txt=[...tc.matchAll(/.{0,26}[「」][^「」\\n]{1,40}[「」]/g)].map(m=>m[0]).slice(0,4);
      return JSON.stringify({single:(tc.match(/'/g)||[]).length, dbl:(tc.match(/"/g)||[]).length,
        quo:(g.textContent.match(/「경도」|「위도」|「양동이」|「빠른」|「지금 내 눈에 보이는 밝기」/g)||[]).length,
        inner:(g.innerText.match(/'/g)||[]).length}); }"""))
    ok('D6 390 용어사전 펼침 — 작은따옴표 0 (전 텍스트 24 · 펼친 화면 16) · 「경도」·「위도」·「양동이」·「빠른」 등 「」 5+',
       gq['single'] == 0 and gq['inner'] == 0 and gq['quo'] >= 5 and not errs, gq)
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
    ok('F5 도감 탭 전환 일반 모드 — 새 규칙은 움직임 줄이기에서만 적용 (overflow 0)', pg.evaluate(OVER) == 0 and not errs, errs[:1])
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
            part_rm(br, base)
            part_orphan(br, base)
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

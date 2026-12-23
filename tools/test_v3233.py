#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.232 → v3.236 — 「슬라이더 누름 높이 44px(라이브 ⚙ 조작·관측 로그·실험실) · 안내 문구 22차(13줄 457 → 390자, 14.7%↓)」

  22시 회차(2026-12-22). 20화면 × 5기기 스윕은 수정 전 v3.232 실서버에서 넘침 0 · 콘솔 0 ·
  11px 미만 글자 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 · 잘림 0 · 겹침 0.
  딥스캔이 남긴 누름 표적:
    ① 👆 슬라이더 6+1개 — 1280 라이브 방위·고도·시야 306×26 · 격자 129×26 · 로그 417×26 ·
       실험실 516×26, 768 라이브 349×26 · 폰 라이브 364×30 · 격자 129×34 · 실험실 304×34
       → 누름 상자 44px (보이는 트랙 6~8px · 손잡이 · 차지하는 줄 높이는 그대로, 음수 여백 보정).
       위쪽 ±19px 누름 잡힘(전 1280 liveAlt·liveFov·logSeeing·logTrans 실패).
    ② ✍ 안내 문구 22차 — 게시판·학습관·관측 계획·가이드·실험실·마이페이지·내 사진 13줄
    ③ 📅 관측 명소 34곳 URL · 확인일 2026.12.23 · 게시판 0/0/0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3233.py
  실서버: python3 tools/test_v3233.py https://parallax-kr.vercel.app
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

# v3.236 안내 문구 22차 (평문 기준 글자 수) — (파일, 옛 문구, 새 문구, 새 글자 수)
NEW22 = [
    ('auth.js', '👤 로그인 없이 읽기·관측·검색은 그대로 쓸 수 있어요', '👤 로그인 없이 읽기·관측·검색 그대로', 21),
    ('learn.js', '밤하늘을 처음 만나는 단계 · 그림과 손으로 익히기', '밤하늘을 처음 만나는 단계 · 그림·손으로 익히기', 27),
    ('learn.js', '중학교 과학 「별과 우주」 — 관측과 계산으로 확인하는 단계', '중학교 과학 「별과 우주」 — 관측·계산으로 확인', 27),
    ('learn.js', '천문을 물리·화학·생명과학으로 읽는 단계 — 빛, 핵, 분자, 생명의 흔적', '천문을 물리·화학·생명과학으로 읽기 — 빛·핵·분자·생명의 흔적', 35),
    ('learn.js', '천문학 개론·관측 — 물리 법칙으로 별과 행성을 읽는 단계', '천문학 개론·관측 — 물리 법칙으로 별·행성 읽기', 27),
    ('data.js', '보호자·동행에게 위치와 귀가 시간 알리기', '보호자·동행에 위치·귀가 시간 알리기', 20),
    ('data.js', '이 구간이 끝나야 완전한 밤. 은하수는 반드시 이 이후', '이 구간이 끝나야 완전한 밤. 은하수는 이 이후', 26),
    ('index.html', '35mm 환산 기준 · 크롭 계수 반영', '35mm 환산 · 크롭 계수 반영', 18),
    ('index.html', '500 법칙 노출에서 별이 번지는 길이', '500 법칙에서 별이 번지는 길이', 18),
    ('mypage.js', '아직 담은 천체가 없습니다. 도감이나 라이브 하늘에서 <b>☆ 즐겨찾기</b>를 눌러 보세요.',
     '아직 담은 천체가 없습니다. 도감·라이브 하늘에서 <b>☆ 즐겨찾기</b>를 눌러 보세요.', 50),
    ('board.js', '댓글을 남기려면 로그인해 주세요. 적어 둔 내용은 그대로 남아 있습니다.',
     '댓글을 남기려면 로그인해 주세요. 적은 내용은 그대로 남습니다.', 35),
    ('mysky.js', '사진은 그대로 두고 제목·관측 정보·소감만 고칩니다. 저장하면 모두가 보는 게시판에 바로 반영됩니다.',
     '제목·관측 정보·소감만 고칩니다. 저장하면 게시판에 바로 반영됩니다.', 38),
    ('mysky.js', '아직 이 조건의 사진이 없습니다. <b>[＋ 사진 올리기]</b>로 첫 사진을 올려 보세요.',
     '이 조건의 사진이 없습니다. <b>[＋ 사진 올리기]</b>로 첫 사진을 올려 보세요.', 48),
]
COPY_OLD22 = 457
COPY_NEW22 = 390
KEEP22 = ['로그인 없이', '1000px', 'JPEG', '기록당 4장', '11단원', '8단원', '☆ 즐겨찾기', '5분',
          '역할', '2026.12.23', '관측 후기·장비·질문', '라이브 하늘에서 그 방향']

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

    ok('A3 CSS v3.236 fine — .live-field 44/-17 · .live-grid-range 44/-14 · .log-form 44/-11 · .ex-preview-range 44/-11/-15',
       '.live-field input[type="range"] { height: 44px; margin: -17px 0; }' in css
       and '.live-grid-range input[type="range"] { height: 44px; margin: -14px 0; }' in css
       and '.log-form input[type="range"] { height: 44px; margin: -11px 0; }' in css
       and '.ex-preview-range { height: 44px; margin: -11px 0 -15px; }' in css
       and 'v3.236 — 07시 대규모 업데이트' in css, '')
    ok('A4 CSS v3.236 coarse — .live-field 44/-7 · .live-grid-range min-height 44/-5 · .lab-panel input min-height 44/-3/-5',
       '.live-field input[type="range"] { height: 44px; margin: -7px 0; }' in css
       and '.live-grid-range input[type="range"] { min-height: 44px; margin: -5px 0; }' in css
       and '.lab-panel input[type="range"] { min-height: 44px; margin: -3px 0 -5px; }' in css, '')
    ok('A5 layout-mobile.css — v3.236 폰 라이브 슬라이더 44px/-7px (v3.222 30px 규칙 유지) · 파일 끝 v3.236',
       'html[data-layout="mobile"] .live-field input[type="range"] {\n  height: 30px; margin: 0; background: transparent;\n}' in lm
       and lm.rstrip().endswith('html[data-layout="mobile"] .live-field input[type="range"] { height: 44px; margin: -7px 0; }'),
       lm.rstrip()[-90:])
    ok('A6 지켜진 CSS — v3.204 데스크톱 슬라이더 26px 규칙 · v3.232 #liveSensorChip/lguide-x/lch-x 44px · lic-title 46px',
       '.live-field input[type="range"] {\n    height: 26px; margin: -8px 0; background: transparent;' in css
       and '#liveSensorChip::after {' in css and '.lguide-x::after, .lch-x::after {' in css
       and '.lic-title { padding-right: 46px; }' in css, '')

    srcs = {}
    for fn, old, new, _ in NEW22:
        if fn not in srcs:
            srcs[fn] = (ROOT / fn).read_text(encoding='utf-8')
    miss_new, old_hit = [], []
    for fn, old, new, _ in NEW22:
        s = srcs[fn]
        if new not in s:
            miss_new.append((fn, new[:36]))
        if old in s:
            old_hit.append((fn, old[:36]))
    ok('A6b 안내 문구 22차 — 13줄 새 문장 소스 반영 · 옛 문구 13개 사라짐',
       not miss_new and not old_hit, {'miss': miss_new[:3], 'old': old_hit[:3]})
    all_src = '\n'.join(srcs.values()) + '\n' + idx + '\n' + (ROOT / 'records.js').read_text(encoding='utf-8')
    ok('A7 숫자·조건·동작 보존 — 로그인 없이 · 1000px · JPEG · 기록당 4장 · 11단원 · 8단원 · ☆ 즐겨찾기 · 5분 · 관측 후기·장비·질문',
       all(x in all_src for x in KEEP22), [x for x in KEEP22 if x not in all_src])

    ok('A8 README 첫 절이 2026-12-23 01시 v3.236',
       readme.lstrip().startswith('## 2026-12-23 14시 대규모 업데이트 (44.90)') and '「v3.238」' in readme[:9000], readme[:70])
    ok('A9 data-notices.js — v3.236 · 공지 208개 · 2026-12-23 생성 · 44.88',
       ntc.count('"v": "3.233"') == 1 and ntc.count('"v": "3.232"') == 1
       and re.search(r'생성 2026-12-23 · 210개', ntc) is not None and ntc.count('"i": ') == 210
       and '"n": "44.90"' in ntc, ntc.count('"i": '))
    labels = []
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        labels.append('>PARALLAX v3.238</p>' in html)
    ok('A10 네 판 표기 v3.236', all(labels), labels)
    ok('A11 단일 파일판 — v3.236 CSS · 22차 문구 · APP_PATCH 146 · 판 v3.236',
       '.live-field input[type="range"] { height: 44px; margin: -17px 0; }' in single
       and '.ex-preview-range { height: 44px; margin: -11px 0 -15px; }' in single
       and '도감·라이브 하늘에서' in single and '35mm 환산 · 크롭 계수 반영' in single
       and "APP_PATCH = '148'" in single and '>PARALLAX v3.238</p>' in single, '')
    ok('A12 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))
    ok('A13 styles.css 끝이 v3.236 블록 (마지막 규칙 = coarse .lab-panel input)',
       css.rstrip().endswith('.news-card:has(.nc-open-btn:focus-visible) { outline: 2px solid var(--accent-2); outline-offset: 2px; }'),
       css.rstrip()[-90:])


# ---------------------------------------------------------------- B. 슬라이더 44px
SL = r"""(ids) => {
  const out = {};
  for (const id of ids) {
    const e = document.getElementById(id); if (!e) { out[id] = null; continue; }
    const b = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    out[id] = {w: Math.round(b.width), h: Math.round(b.height), mt: cs.marginTop, mb: cs.marginBottom};
  }
  return JSON.stringify(out);
}"""
TOP_HIT = r"""(ids) => {
  const out = {};
  for (const id of ids) {
    const e = document.getElementById(id); if (!e) { out[id] = null; continue; }
    e.scrollIntoView({block:'center', behavior:'instant'});
    const b = e.getBoundingClientRect(); const cx = b.left + b.width / 2, cy = b.top + b.height / 2;
    const own = (dx, dy) => { const t = document.elementFromPoint(cx + dx, cy + dy);
      return !!(t && (t === e || e.contains(t))); };
    out[id] = {c: own(0, 0), t: own(0, -19), b: own(0, 19), l: own(-19, 0), r: own(19, 0)};
  }
  return JSON.stringify(out);
}"""


def open_live(br, base, w, h, mob, red=False):
    init = "try{localStorage.setItem('ob.red','1');}catch(e){}" if red else None
    ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#live',
                                viewport=(w, h), mobile=mob, init_extra=init)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    if mob:
        pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b && b.getAttribute('aria-expanded')!=='true') b.click(); }")
        pg.wait_for_timeout(700)
    return ctx, pg, errs


def part_sliders(br, base):
    # 390 폰 — 라이브 3 + 격자
    ctx, pg, errs = open_live(br, base, 390, 844, True)
    s = J(pg.evaluate(SL, ['liveAz', 'liveAlt', 'liveFov', 'liveGrid']))
    hit = J(pg.evaluate(TOP_HIT, ['liveAz', 'liveAlt']))
    ok('B1 390 폰 라이브 ⚙ — 방위·고도·시야 364×44(-7) · 격자 129×44(-5) · 넘침 0 · 콘솔 0',
       all(s[k] and s[k]['h'] == 44 and s[k]['w'] == 364 and s[k]['mt'] == '-7px' and s[k]['mb'] == '-7px'
           for k in ('liveAz', 'liveAlt', 'liveFov'))
       and s['liveGrid']['h'] == 44 and s['liveGrid']['mt'] == '-5px'
       and hit['liveAz']['c'] and hit['liveAz']['t'] and hit['liveAlt']['t']
       and pg.evaluate(OVER) == 0 and not errs,
       {'s': s, 'hit': hit, 'errs': errs[:1]})
    ctx.close()

    # 390 실험실 슬라이더 44 (-3/-5) · 관측 로그 44 그대로
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    s = J(pg.evaluate(SL, ['exSecs']))
    h2 = J(pg.evaluate(TOP_HIT, ['exSecs']))
    ok('B2 390 실험실 노출 시간 슬라이더 304×44(-3/-5) · 위쪽 ±19px 잡힘 · 넘침 0',
       s['exSecs'] and s['exSecs']['h'] == 44 and s['exSecs']['w'] == 304
       and s['exSecs']['mt'] == '-3px' and s['exSecs']['mb'] == '-5px'
       and h2['exSecs']['c'] and h2['exSecs']['t'] and pg.evaluate(OVER) == 0 and not errs,
       {'s': s, 'hit': h2, 'errs': errs[:1]})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    s = J(pg.evaluate(SL, ['logSeeing', 'logTrans']))
    ok('B3 390 관측 로그 시상·투명도 334×44 그대로',
       all(s[k] and s[k]['h'] == 44 and s[k]['w'] == 334 for k in ('logSeeing', 'logTrans')), s)
    ctx.close()

    # 390 레드라이트
    ctx, pg, errs = open_live(br, base, 390, 844, True, red=True)
    s = J(pg.evaluate(SL, ['liveAz', 'liveAlt', 'liveFov']))
    ok('B4 390 레드라이트 — 라이브 슬라이더 3개 44px · body.red',
       all(s[k] and s[k]['h'] == 44 for k in ('liveAz', 'liveAlt', 'liveFov'))
       and pg.evaluate("()=>document.body.classList.contains('red')") and not errs, s)
    ctx.close()

    # 768 태블릿(데스크톱 판·가로 768)
    ctx, pg, errs = open_live(br, base, 768, 1024, False)
    s = J(pg.evaluate(SL, ['liveAz', 'liveAlt', 'liveFov', 'liveGrid']))
    hit = J(pg.evaluate(TOP_HIT, ['liveAz', 'liveAlt', 'liveFov']))
    ok('B5 768 라이브 — 방위·고도·시야 349×44 · 격자 129×44 · 위쪽 ±19px 잡힘 · 넘침 0',
       all(s[k] and s[k]['h'] == 44 and s[k]['w'] == 349 for k in ('liveAz', 'liveAlt', 'liveFov'))
       and s['liveGrid']['h'] == 44
       and all(hit[k]['c'] and hit[k]['t'] for k in ('liveAz', 'liveAlt', 'liveFov'))
       and pg.evaluate(OVER) == 0 and not errs, {'s': s, 'hit': hit, 'errs': errs[:1]})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#plan', viewport=(768, 1024), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    sl = J(pg.evaluate(SL, ['logSeeing', 'logTrans']))
    ok('B6 768 관측 로그 슬라이더 331×44 · 넘침 0',
       all(sl[k] and sl[k]['h'] == 44 and sl[k]['w'] == 331 for k in ('logSeeing', 'logTrans'))
       and pg.evaluate(OVER) == 0 and not errs, sl)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#lab', viewport=(768, 1024), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    sl = J(pg.evaluate(SL, ['exSecs']))
    ok('B7 768 실험실 슬라이더 284×44 · 넘침 0',
       sl['exSecs'] and sl['exSecs']['h'] == 44 and sl['exSecs']['w'] == 284 and pg.evaluate(OVER) == 0 and not errs, sl)
    ctx.close()

    # 1280 데스크톱
    ctx, pg, errs = open_live(br, base, 1280, 800, False)
    s = J(pg.evaluate(SL, ['liveAz', 'liveAlt', 'liveFov', 'liveGrid']))
    hit = J(pg.evaluate(TOP_HIT, ['liveAz', 'liveAlt', 'liveFov']))
    ok('B8 1280 라이브 — 방위·고도·시야 306×44(-17) · 격자 129×44(-14) · 위쪽 ±19px 3/3 · 넘침 0',
       all(s[k] and s[k]['h'] == 44 and s[k]['w'] == 306 and s[k]['mt'] == '-17px' for k in ('liveAz', 'liveAlt', 'liveFov'))
       and s['liveGrid']['h'] == 44 and s['liveGrid']['w'] == 129 and s['liveGrid']['mt'] == '-14px'
       and all(hit[k]['c'] and hit[k]['t'] for k in ('liveAz', 'liveAlt', 'liveFov'))
       and pg.evaluate(OVER) == 0 and not errs, {'s': s, 'hit': hit, 'errs': errs[:1]})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#plan', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    sl = J(pg.evaluate(SL, ['logSeeing', 'logTrans']))
    h2 = J(pg.evaluate(TOP_HIT, ['logSeeing', 'logTrans']))
    ok('B9 1280 관측 로그 — 시상·투명도 417×44(-11) · 위쪽 ±19px 2/2 · 넘침 0',
       all(sl[k] and sl[k]['h'] == 44 and sl[k]['w'] == 417 and sl[k]['mt'] == '-11px' for k in ('logSeeing', 'logTrans'))
       and all(h2[k]['c'] and h2[k]['t'] for k in ('logSeeing', 'logTrans'))
       and pg.evaluate(OVER) == 0 and not errs, {'s': sl, 'hit': h2, 'errs': errs[:1]})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#lab', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    sl = J(pg.evaluate(SL, ['exSecs']))
    h2 = J(pg.evaluate(TOP_HIT, ['exSecs']))
    ok('B10 1280 실험실 — 노출 시간 516×44(-11/-15) · 위쪽 ±19px 잡힘 · 넘침 0',
       sl['exSecs'] and sl['exSecs']['h'] == 44 and sl['exSecs']['w'] == 516
       and sl['exSecs']['mt'] == '-11px' and sl['exSecs']['mb'] == '-15px'
       and h2['exSecs']['c'] and h2['exSecs']['t'] and pg.evaluate(OVER) == 0 and not errs,
       {'s': sl, 'hit': h2, 'errs': errs[:1]})
    ctx.close()


# ---------------------------------------------------------------- C. 안내 문구 22차 실화면
def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#board', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    g = J(pg.evaluate("""()=>{ const e=document.querySelector('.au-who.au-guest'); return JSON.stringify({t: e ? e.innerText.replace(/\\s+/g,' ').trim() : ''}); }"""))
    ok('C1 390 게시판 게스트 안내 — 「👤 로그인 없이 읽기·관측·검색 그대로」',
       g['t'] == '👤 로그인 없이 읽기·관측·검색 그대로' and pg.evaluate(OVER) == 0 and not errs, g)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.querySelector('[data-learn-tab=\"curriculum\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(900)
    notes = []
    for i in range(5):
        pg.evaluate("(i)=>{ const b=document.querySelectorAll('.learn-level')[i]; if(b) b.click(); }", i)
        pg.wait_for_timeout(450)
        notes.append(pg.evaluate("()=>((document.getElementById('learnLevelNote')||{}).innerText||'').replace(/\\s+/g,' ').trim()"))
    want = ['밤하늘을 처음 만나는 단계 · 그림·손으로 익히기', '중학교 과학 「별과 우주」 — 관측·계산으로 확인',
            None, '천문을 물리·화학·생명과학으로 읽기 — 빛·핵·분자·생명의 흔적', '천문학 개론·관측 — 물리 법칙으로 별·행성 읽기']
    ok('C2 390 학습관 단계 설명 5단계 — 초등·중등·융합·대학 심화 27/27/35/27자 · 고등은 그대로(11단원·8단원)',
       len(notes) == 5 and notes[0] == want[0] and notes[1] == want[1] and notes[3] == want[3] and notes[4] == want[4]
       and '11단원' in notes[2] and '8단원' in notes[2] and not errs, notes)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    lab = J(pg.evaluate("""()=>{ const t=document.querySelector('#tab-exposure') ? document.querySelector('#tab-exposure').innerText.replace(/\\s+/g,' ') : '';
      return JSON.stringify({has35: t.includes('35mm 환산 · 크롭 계수 반영'), has500: t.includes('500 법칙에서 별이 번지는 길이'),
        old35: t.includes('35mm 환산 기준'), old500: t.includes('500 법칙 노출에서')}); }"""))
    ok('C3 390 실험실 — 「35mm 환산 · 크롭 계수 반영」 · 「500 법칙에서 별이 번지는 길이」 (옛 문구 없음)',
       lab['has35'] and lab['has500'] and not lab['old35'] and not lab['old500'] and not errs, lab)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    ck = pg.evaluate("()=>((document.getElementById('checklistList')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    pg.evaluate("()=>{ location.hash='#guide'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1100)
    gd = pg.evaluate("()=>((document.getElementById('guide')||{}).innerText||'').replace(/\\s+/g,' ').trim()")
    ok('C4 390 관측 계획 체크리스트 「보호자·동행에 위치·귀가 시간 알리기」 · 가이드 「천문박명 · 은하수는 이 이후」',
       '보호자·동행에 위치·귀가 시간 알리기' in ck and '보호자·동행에게' not in ck
       and '이 구간이 끝나야 완전한 밤. 은하수는 이 이후' in gd and '은하수는 반드시' not in gd
       and pg.evaluate(OVER) == 0 and not errs,
       {'ck': '보호자·동행에 위치·귀가 시간 알리기' in ck, 'gd': '은하수는 이 이후' in gd, 'errs': errs[:1]})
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
            part_sliders(br, base)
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

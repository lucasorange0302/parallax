#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.226 → v3.227 — 「오늘 밤 추천 천체 카드 잘림 해소(360 49px · 390 19px · 768 41px · 1024 65px → 0) · 라이브 센서 버튼 「부드럽게」 3px 넘침 0 · 안내 문구 16차(8줄 577 → 504자, 12.7%↓)」

  04시 회차(2026-12-22). 20화면 × 5기기 실측에서 `overflow: clip` 패널 안쪽 내용이 잘리는지까지 연
  잘림 스캔으로 찾은 「오늘 밤 추천 천체」 카드(.target-item) 넘침을 고쳤습니다.
    ① 🪐 「오늘 밤」 추천 천체 카드 — .target-list minmax(0,1fr) · .target-item min-width 0 · 배지 공백 줄바꿈
    ② 🎚 라이브 센서 버튼 「부드럽게」 — .sens-btn 좌우 여백 8 → 6px(3px 넘침 0)
    ③ ✍ 안내 문구 16차: 8줄 577 → 504자(12.7%↓). 숫자·조건·동작은 그대로.
    ④ 📅 관측 명소 34곳 URL(HTTP 정상 32 · 강화 마니산 브라우저 200 · 제주별빛누리 WAF 이 환경 차단) · 확인일 2026.12.22 · 게시판 0/0/0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3227.py
  실서버: python3 tools/test_v3227.py https://parallax-kr.vercel.app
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

# v3.227 안내 문구 16차 (평문 기준 글자 수)
NEW_COPY = [
    ('catalog-sub', '검색창 하나로 13만 5천 종(대표 127 · 내장 2,589 · HYG 별 11만 6천 · 별자리 88). 카드를 누르면 사진·상세·라이브 찾기.', 82),
    ('calendar-sub', '한국천문연구원(KASI)·IMO·NASA 일정. 시각은 한국 표준시(KST). 날짜를 누르면 그날 밤으로 갑니다.', 63),
    ('lab-sub', '별 점상 노출·망원경 배율·시야·사출동공·등급·거리 변환을 계산합니다. 노출을 바꾸면 별이 늘어나는 그림이 보입니다.', 65),
    ('mypage-sub', '로그인·닉네임·이메일, ⭐ 즐겨찾기, 내 글·사진·댓글. 로그인 없이도 관측·퀴즈 기록은 이 기기에 남습니다.', 61),
    ('mp-empty', '로그인하면 내 게시글·하늘 사진·댓글이 여기에 모입니다. 「⏳ 검토 대기 중」인 글도 내 계정에서 보입니다.', 60),
    ('cc-hint', '위 = 구름양(%), 아래 띠 = 관측 지수, 파란 기둥 = 강수량. 칸을 눌러 그 시각으로.', 52),
    ('guide-twilight', '해 진 뒤 어두워지기까지 여름 1시간 55분, 겨울 1시간 30분(서울). 출발은 「일몰 + 1시간 30분(여름 2시간)」 기준.', 72),
]
TOP3_TAIL = '= 방위·고도 · 막대 = 고도 20° 이상 보이는 시간 · 흰 줄 = 지금'
TOP3_LEN = 49   # 「남 66°」 같은 방위·고도 예시(6자) 포함
COPY_OLD = 577
COPY_NEW = 504
OLD_PHRASES = [
    '확장 성도 · HYG 별', '달력</b>에서 날짜를 누르면', '별 점상 노출, 망원경 배율',
    '내가 쓴 글·사진·댓글', '로그인하면 내가 쓴 게시글', '위 숫자 = 그 시각 구름양',
    '못 미치면 「지평선 위」', '시간 30분가량(서울 · 위도에 따라 다름)',
]

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    ld = (ROOT / 'layout-desktop.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    mypage = (ROOT / 'mypage.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.230 (APP_PATCH 140 · RELEASE 39)',
       "const APP_PATCH = '140'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-22.4', "var VERSION = '2026-12-22.4'" in sw)
    ok('A3 「오늘 밤」 추천 천체 격자 CSS — .target-list minmax(0,1fr) · .target-item minmax(0,1fr) auto · min-width 0 · 데스크톱 repeat(2, minmax(0,1fr))',
       '.target-list { display: grid; grid-template-columns: minmax(0, 1fr); min-width: 0; gap: 8px; }' in css
       and 'display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 4px 12px; min-width: 0;' in css
       and 'html[data-layout="desktop"] .target-list { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 9px; }' in ld
       and 'html[data-layout="desktop"] .target-list { grid-template-columns: 1fr 1fr; gap: 9px; }' not in ld
       and '.target-list { display: grid; gap: 8px; }' not in css, '')
    ok('A4 배지 줄바꿈 — .target-item .state-tag margin-left 0 · app.js 타입·상태 배지 사이 공백',
       '.target-item .state-tag { margin-left: 0; }' in css
       and "esc(o.type) + '</span> ' +" in app
       and "'<span class=\"state-tag\">' + esc(r.state) + '</span>'" in app, '')
    ok('A5 라이브 센서 버튼 CSS — .sens-btn flex 1 1 auto · padding 3px 6px (기준 0·8px → auto·6px)',
       'flex: 1 1 auto; min-height: 44px; min-width: 44px; padding: 3px 6px; border-radius: 99px;' in css
       and 'padding: 3px 8px; border-radius: 99px;' not in css, '')

    plain_idx = re.sub(r'<[^>]+>', '', idx)
    plain_idx = re.sub(r'\s+', ' ', plain_idx)
    src_ok = {
        'catalog-sub': '검색창 하나로 13만 5천 종(대표 127 · 내장 2,589 · HYG 별 11만 6천 · 별자리 88). 카드를 누르면 사진·상세·라이브 찾기.' in plain_idx,
        'calendar-sub': '한국천문연구원(KASI)·IMO·NASA 일정. 시각은 한국 표준시(KST). 날짜를 누르면 그날 밤으로 갑니다.' in plain_idx,
        'lab-sub': '별 점상 노출·망원경 배율·시야·사출동공·등급·거리 변환을 계산합니다. 노출을 바꾸면 별이 늘어나는 그림이 보입니다.' in plain_idx,
        'mypage-sub': '로그인·닉네임·이메일, ⭐ 즐겨찾기, 내 글·사진·댓글. 로그인 없이도 관측·퀴즈 기록은 이 기기에 남습니다.' in plain_idx,
        'mp-empty': '로그인하면 내 게시글·하늘 사진·댓글이 여기에 모입니다.' in mypage and '「⏳ 검토 대기 중」인 글도 내 계정에서 보입니다.' in mypage,
        'cc-hint': "'위 = 구름양(%), 아래 띠 = 관측 지수, 파란 기둥 = 강수량. 칸을 눌러 그 시각으로.'" in app,
        'top3': "= 방위·고도' : '카드의 「남 38°」처럼 적힌 값 = 방위·고도') +\n      ' · 막대 = 고도 20° 이상 보이는 시간 · 흰 줄 = 지금</p>';" in app,
        'guide-twilight': '해 진 뒤 어두워지기까지 여름 1시간 55분, 겨울 1시간 30분(서울). 출발은 「일몰 + 1시간 30분(여름 2시간)」 기준.' in plain_idx,
    }
    old_hit = [x for x in OLD_PHRASES if x in plain_idx or x in app or x in mypage]
    ok('A6 안내 문구 16차 — 8줄 새 문장(HTML·JS) · 옛 문구 8개 사라짐',
       all(src_ok.values()) and not old_hit, {'miss': [k for k, v in src_ok.items() if not v], 'old': old_hit[:4]})
    ok('A7 README 첫 절이 2026-12-22 14시 v3.230',
       readme.lstrip().startswith('## 2026-12-22 14시') and '「v3.230」' in readme[:8000], readme[:60])
    ok('A8 data-notices.js — v3.227 · 공지 199개 · 2026-12-22 생성',
       ntc.count('"v": "3.230"') == 1 and ntc.count('"v": "3.228"') == 1
       and re.search(r'생성 2026-12-22 · 202개', ntc) is not None and ntc.count('"i": ') == 202
       and '"n": "44.82"' in ntc,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A9 %s 표기 v3.230' % f, '>PARALLAX v3.230</p>' in html)
    ok('A10 단일 파일판 — 16차 문구 · target-list minmax · state-tag 공백 · sens-btn auto 6px · APP_PATCH 140 · 판 v3.230',
       '<b>검색창 하나</b>로 13만 5천 종(대표 127 · 내장 2,589 · HYG 별 11만 6천 · 별자리 88).' in single
       and '별 점상 노출·망원경 배율·시야·사출동공·등급·거리 변환을 계산합니다.' in single
       and 'grid-template-columns: minmax(0, 1fr); min-width: 0; gap: 8px;' in single
       and "esc(o.type) + '</span> ' +" in single
       and 'padding: 3px 6px; border-radius: 99px;' in single
       and "APP_PATCH = '140'" in single and '>PARALLAX v3.230</p>' in single, '')
    ok('A11 최종 확인일 2026.12.22 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.22</b>' in idx and '정보 최종 확인일 2026.12.22.' in idx
       and '최종 확인 2026.12.22 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-22';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))


# ---------------------------------------------------------------- B. 「오늘 밤」 추천 천체 카드
TARGET_JS = r"""() => {
  const t = document.querySelector('#tonightTargets'); if (!t) return 'null';
  const panel = t.closest('.panel'); const pr = panel.getBoundingClientRect();
  const cs = getComputedStyle(t); const tr = t.getBoundingClientRect();
  const items = [...t.children].filter(c => c.classList.contains('target-item'));
  const meas = items.slice(0, 6).map(it => {
    const r = it.getBoundingClientRect(); const ics = getComputedStyle(it);
    const btn = it.querySelector('.aim-btn'); const br = btn ? btn.getBoundingClientRect() : null;
    const tag = it.querySelector('.state-tag'); const tg = tag ? tag.getBoundingClientRect() : null;
    const head = it.firstElementChild; const hr = head ? head.getBoundingClientRect() : null;
    return {w: Math.round(r.width), right: Math.round(r.right), cols: ics.gridTemplateColumns, minW: ics.minWidth,
      btnW: br ? Math.round(br.width) : 0, btnH: br ? Math.round(br.height) : 0, btnText: btn ? btn.innerText.trim() : '',
      tagRight: tg ? Math.round(tg.right) : 0, headRight: hr ? Math.round(hr.right) : 0,
      over: Math.max(0, Math.round(r.right - pr.right))};
  });
  return JSON.stringify({vw: innerWidth, n: items.length, panelR: Math.round(pr.right),
    listL: Math.round(tr.left), listR: Math.round(tr.right), sw: t.scrollWidth, cw: t.clientWidth,
    cols: cs.gridTemplateColumns, items: meas, docOver: document.documentElement.scrollWidth - document.documentElement.clientWidth});
}"""


def part_targets(br, base):
    # 360·390 모바일 — 1열
    for w, h in [(360, 800), (390, 844)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(w, h), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        t = J(pg.evaluate(TARGET_JS))
        ok('B1 %d 「오늘 밤」 추천 천체 카드 — 1열(용기 %dpx) · scrollWidth == clientWidth · 카드 %dpx 안쪽 · 잘림 0 (전 %s)' % (
                w, t['cw'], t['items'][0]['w'] if t['items'] else 0,
                '367 > 304 (+49px)' if w == 360 else '367 > 334 (+19px)'),
           t and t['n'] >= 10 and t['sw'] == t['cw'] and t['cols'].split() and len(t['cols'].split()) == 1
           and all(i['right'] <= t['listR'] and i['over'] == 0 and i['minW'] == '0px' for i in t['items'])
           and t['docOver'] == 0 and not errs, t)
        ctx.close()

    # 768·1024·1280 데스크톱 — 2열
    for w, h, before in [(768, 1024, '379+358 > 336 (+41px)'), (1024, 768, '379+358 > 324 (+65px)'), (1280, 800, '453 = 453 (그대로)')]:
        ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(w, h), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(2400)
        t = J(pg.evaluate(TARGET_JS))
        ok('B2 %d 「오늘 밤」 추천 천체 카드 — 2열(용기 %dpx) · scrollWidth == clientWidth · 카드 %s · 잘림 0 (전 %s)' % (
                w, t['cw'], '/'.join(str(i['w']) for i in t['items'][:2]), before),
           t and t['n'] >= 10 and t['sw'] == t['cw'] and len(t['cols'].split()) == 2
           and t['cols'].split()[0] == t['cols'].split()[1]
           and all(i['right'] <= t['listR'] and i['over'] == 0 and i['minW'] == '0px' for i in t['items'])
           and t['docOver'] == 0 and not errs, t)
        ctx.close()

    # 390 — 🎯 버튼 크기·글자 그대로(v3.220 기준 호환) · 배지가 머리 칸 안에
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    t = J(pg.evaluate(TARGET_JS))
    it = t['items'][0]
    ok('B3 390 🎯 「라이브 하늘에서 찾기」 155×44 그대로 · 상태 배지가 머리 칸(147px) 안 · 이름 줄바꿈 허용',
       it['btnW'] == 155 and it['btnH'] == 44 and it['btnText'] == '🎯 라이브 하늘에서 찾기'
       and it['tagRight'] <= it['headRight'], it)
    ctx.close()

    # 390 — 카드 안 🎯 를 눌러도 라이브 하늘 찾기로 간다 (잘림 없이 누를 수 있음)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    r = J(pg.evaluate("""async () => {
      const a = document.querySelector('#tonightTargets .aim-btn'); if (!a) return JSON.stringify({no: 1});
      a.scrollIntoView({ block: 'center', inline: 'nearest', behavior: 'instant' });
      await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
      const b = a.getBoundingClientRect();
      const top = document.elementFromPoint(b.right - 6, b.top + b.height / 2);
      const hitBtn = !!top && (top === a || a.contains(top));
      if (top) top.click();
      await new Promise(r => setTimeout(r, 900));
      const gd = document.getElementById('liveGuide');
      return JSON.stringify({hitBtn: hitBtn, right: Math.round(b.right), hash: location.hash, guide: gd ? !gd.hidden : false});
    }"""))
    ok('B4 390 카드 🎯 버튼 오른쪽 끝(잘려 있던 자리)을 눌러도 눌리고 라이브 하늘 찾기 안내가 켜짐',
       r.get('hitBtn') and r.get('right', 999) <= 362 and r.get('hash', '').startswith('#live') and r.get('guide'), r)
    ctx.close()


# ---------------------------------------------------------------- C. 센서 버튼 「부드럽게」
SENS_JS = r"""() => {
  const out = [...document.querySelectorAll('.sens-btn')].filter(e => e.getClientRects().length).map(b => {
    const r = b.getBoundingClientRect(); const cs = getComputedStyle(b);
    return {t: b.innerText.trim(), w: Math.round(r.width), h: Math.round(r.height), sw: b.scrollWidth, cw: b.clientWidth, pad: cs.padding};
  });
  return JSON.stringify(out);
}"""


def part_sens(br, base):
    for w, h, mob in [(768, 1024, False), (1280, 800, False), (390, 844, True)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#live', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        # 조작 패널을 연다(폰은 ⚙ 조작, 넓은 화면은 늘 열려 있음)
        pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b && b.getAttribute('aria-expanded')==='false') b.click(); }")
        pg.wait_for_timeout(700)
        s = J(pg.evaluate(SENS_JS))
        bad = [x for x in s if x['sw'] > x['cw'] + 0.5]
        ok('C1 %d 라이브 센서 버튼 3개(%s) — 높이 44px · 글자 넘침 0 (전 「부드럽게」 52 > 49 +3px)' % (
            w, ', '.join(x['t'] for x in s) or '없음'),
           len(s) == 3 and all(x['h'] >= 44 and x['sw'] <= x['cw'] + 0.5 for x in s) and not bad and not errs,
           {'items': s, 'bad': bad})
        ctx.close()


# ---------------------------------------------------------------- D. 안내 문구 16차 (화면)
COPY_JS = r"""() => {
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();
  const pick = (sel, kw) => { const e = [...document.querySelectorAll(sel)];
    for (const x of e) { const t = norm(x.textContent); if (!kw || t.includes(kw)) return t; } return ''; };
  return JSON.stringify({
    'catalog-sub': pick('#catalog .section-sub', '13만 5천 종'),
    'calendar-sub': pick('#calendar .section-sub', '한국천문연구원'),
    'lab-sub': pick('#lab .section-sub', '별 점상 노출'),
    'mypage-sub': pick('#mypage .section-sub', '⭐ 즐겨찾기'),
    'mp-empty': pick('#mpList .mp-empty', '로그인하면'),
    'cc-hint': pick('#today .cc-hint', '구름양'),
    'guide-twilight': pick('#guide .panel-foot', '해 진 뒤'),
  });
}"""


def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2000)
    got = {}
    for st in ('today', 'catalog', 'calendar', 'lab', 'guide', 'mypage'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(1100 if st in ('catalog', 'lab') else 800)
        got.update(J(pg.evaluate(COPY_JS)))
    # Open-Meteo 429(일일 한도)면 시각별 관측 지수 칸·cc-hint 가 없을 수 있음(전 회차와 같은 대응)
    cloud_missing = not got.get('cc-hint')
    rows = [(k, t, w) for k, t, w in NEW_COPY if not (cloud_missing and k == 'cc-hint')]
    lens = {k: len(got.get(k, '')) for k, _, _ in rows}
    bad = [(k, got.get(k, '')[:64], lens[k], w) for k, t, w in rows if got.get(k) != t or lens[k] != w]
    expect_total = COPY_NEW - (52 if cloud_missing else 0)
    ok('D1 390 안내 문구 16차 — %d줄 + 오늘 밤 힌트(합 %d자, 전 %d자, 12.7%%↓%s) · 줄마다 새 문장·글자 수 일치' % (
        len(rows), sum(lens.values()) + TOP3_LEN, COPY_OLD, ' · 예보 429면 구름 안내 생략' if cloud_missing else ''),
       not bad and sum(lens.values()) + TOP3_LEN == expect_total, bad[:4] or (sum(lens.values()) + TOP3_LEN))
    pg.evaluate("()=>{ location.hash='#today'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(900)
    top = J(pg.evaluate("""()=>{ const e=document.querySelector('#today .top3-note'); return JSON.stringify(e? e.textContent.replace(/\\s+/g,' ').trim() : ''); }"""))
    ok('D2 오늘 밤 「위 카드 읽기」 안내 — %s' % TOP3_TAIL,
       top.endswith(TOP3_TAIL) and re.search(r'^「[가-힣]{1,3} \d+°」= 방위·고도', top) is not None and len(top) == TOP3_LEN, top)
    body = pg.evaluate("()=>document.body.innerText")
    old_vis = [x for x in ['내가 쓴 글·사진·댓글', '내가 쓴 게시글', '위 숫자 = 그 시각'] if x in body]
    ok('D3 390 화면에 옛 문구 남지 않음', not old_vis and not errs, old_vis)
    kept = all(x in ' '.join(got.values()) for x in ['13만 5천 종', '대표 127', '2,589', 'HYG 별 11만 6천', '별자리 88',
                                                     'KASI', 'KST', '1시간 55분', '1시간 30분', '여름 2시간'])
    ok('D4 숫자·조건 유지 — 13만 5천 종 · 대표 127 · 2,589 · HYG 별 11만 6천 · 별자리 88 · KASI · KST · 1시간 55분 · 1시간 30분 · 여름 2시간',
       kept, '')
    ok('D5 390 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- E. 오늘 밤 = 달력 22시
def part_today(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    t = {}
    for _ in range(16):
        t = J(pg.evaluate("""()=>{ const g=id=>(document.getElementById(id)||{}).innerText||''; return JSON.stringify({num:g('heroScoreNum').trim(), pct:g('heroMoonPct'), cloud:g('heroCloud'), dark:g('heroDarkHours')}); }"""))
        if re.search(r'달 없는 시간 (\d+)분', t.get('dark', '')) and re.search(r'(\d+)%', t.get('pct', '')):
            break
        pg.wait_for_timeout(500)
    pg.evaluate("()=>{ location.hash='#calendar'; window.scrollTo(0,0); }")
    pg.wait_for_timeout(1500)
    c = J(pg.evaluate("""()=>{ const cur=document.querySelector('.skc-day.is-today'); return JSON.stringify({label:cur?cur.getAttribute('aria-label'):'', txt:cur?cur.innerText.replace(/\\s+/g,' '):''}); }"""))
    lab = c['label']
    mpct = re.search(r'(\d+)%', t['pct']).group(1)
    md = re.search(r'달 없는 시간 (\d+)분', t['dark'])
    if md:
        dark_lbl = '달 없는 시간 %s분' % md.group(1)
        dark_ok = dark_lbl in lab
    else:
        dark_lbl = '달 없는 시간 거의 없음'
        dark_ok = ('달이 밤새 떠 있음' in lab) or ('달 없는 시간' in lab)
    if '%' in t['cloud']:
        cloud_word = t['cloud'].split('·')[-1].strip() if '·' in t['cloud'] else ''
        cloud_ok = ('구름 %s%%' % t['cloud'].split('%')[0]) in lab or (cloud_word and cloud_word in lab)
    else:
        cloud_ok = ('예보 연결 실패' in t['cloud']) and ('맑은 하늘 가정' in lab)
    ok('E1 「오늘 밤」 요약 카드 = 달력 오늘 칸(22시 기준) — 지수 %s점 · 달 %s%% · %s · 구름 %s' % (t['num'], mpct, dark_lbl, t['cloud']),
       ('관측 지수 %s점' % t['num']) in lab and ('달 %s%%' % mpct) in lab and dark_ok
       and cloud_ok and not errs,
       {'today': t, 'cal': lab})
    ctx.close()


# ---------------------------------------------------------------- F. 지켜진 것
SMALL_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const out = [];
  for (const el of document.querySelectorAll('section[data-view] *')) {
    if (!vis.some(v => v.contains(el))) continue;
    if (el.closest('[hidden]')) continue;
    if (el.children.length) continue;
    const t = (el.innerText || '').trim(); if (!t) continue;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const fs = parseFloat(cs.fontSize); if (fs > 0 && fs < 11) out.push({fs: Math.round(fs*10)/10, cls: (el.className || el.tagName).toString().slice(0,24), t: t.slice(0,14)});
  }
  return JSON.stringify({n: out.length, ex: out.slice(0, 8)});
}"""


def part_keep(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    bad = []
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 900)
        r = J(pg.evaluate(SMALL_JS))
        if r['n']:
            bad.append({'st': st, 'n': r['n'], 'ex': r['ex'][:2]})
    ok('F1 390 20화면 11px 미만 글자 0개 그대로 · 가로 넘침 0', not bad, bad[:2])
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    chips = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#typeFilters .chip')].map(c=>Math.round(c.getBoundingClientRect().height)))"""))
    ok('F2 도감 갈래 칩 8개 44px 유지', len(chips) == 8 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips)})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    a = J(pg.evaluate("""()=>JSON.stringify({btnNow: (document.getElementById('btnNow')||{}).title||'', ccTabs: (getComputedStyle(document.querySelector('.cc-sc')||document.body).fontVariantNumeric||''),
      ccBtns: document.querySelectorAll('button.cc-sc[data-abs]').length, live: document.querySelectorAll('button.cc-sc').length,
      ccSize: (()=>{const e=document.querySelector('button.cc-sc'); if(!e) return ''; const r=e.getBoundingClientRect(); return Math.round(r.width)+'x'+Math.round(r.height);})()})"""))
    ok('F3 지켜진 기준 — 「지금」 버튼 title · tabular-nums · 예보 수신 시 지수 칸 24×44 유지(예보 연결 실패 시 생략)',
       '현재 시각' in a['btnNow'] and 'tabular-nums' in a['ccTabs'] and (a['ccBtns'] == 0 or (a['ccBtns'] >= 10 and a['ccSize'] == '24x44')), a)
    ctx.close()

    # 별자리 격자(v3.226) 그대로 — 390 2열 164+164
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const b=document.querySelector('[data-cat-tab=\"const\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(800)
    g = J(pg.evaluate("""()=>{ const g=document.querySelector('#conGrid'); if(!g) return 'null'; const cs=getComputedStyle(g); const cs2=[...g.children].filter(c=>c.classList.contains('con-card')).slice(0,2).map(c=>Math.round(c.getBoundingClientRect().width)); return JSON.stringify({sw:g.scrollWidth, cw:g.clientWidth, w:cs2, cols:cs.gridTemplateColumns}); }"""))
    ok('F4 별자리 도감 2열 격자 그대로 — 390 164+164 = 334px · scrollWidth == clientWidth', g and g['w'] == [164, 164] and g['sw'] == g['cw'] == 334, g)
    ctx.close()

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
    ok('F5 20화면 × 390·1280 — 가로 넘침 0 · 콘솔 오류 0', not issues, issues[:3])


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
            part_targets(br, base)
            part_sens(br, base)
            part_copy(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

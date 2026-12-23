#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.220 → v3.227 — 「외계행성 모달·카드 정돈 · 외계행성 갤러리 모항성 주변 안내 · 학습관 단원 수 정합 · 안내 문구 10차」

  14시 회차(2026-12-21). 20화면 × 5기기 실측에서 찾은 외계행성·학습관 문제를 고쳤습니다.
    ① 🪐 외계행성 상세 14칸: 줄 높이 86/60 들쭉날쭉 → 모두 같음(360·390 74px · 1280 77px).
       1280 칸 폭 134px(4열) → 182px(3열)로 넓혀 2~3줄 값 5칸 → 1칸(질량만 2줄).
       「필요 장비: 관측 불가 (사진 · 연구 대상)」 → 「관측 불가」. 1280 카드 메타 3줄 → 2×2.
    ② 🔭 외계행성 갤러리: 「사진 불러오는 중…」 → 「모항성 주변 하늘 사진 불러오는 중…」,
       캡션·제목·출처에 「모항성 주변 실제 하늘」·「행성 자체는 보이지 않습니다」 명시.
       HD 209458 b 등 14종이 항성으로 잘못 분류되던 것(isStar) 수정, 외계행성은 NASA 검색 건너뜀.
    ③ 📚 학습관: 고등 공통과학 묶음 배지 7단원(실제 11단원) → 11단원 · 단계 안내 4+4 → 11+8단원.
       묶음 배지를 실제 단원 수에서 다시 셉니다. 학습관 머리 「80단원 · Q&A 100문항 · 실험실 3종」.
    ④ ✍ 안내 문구 10차: 10줄 474 → 410자(13.5%↓), 숫자·조건·동작은 그대로.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3221.py
  실서버: python3 tools/test_v3221.py https://parallax-kr.vercel.app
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

# v3.227 안내 문구 10차 (평문 기준 글자 수)
NEW_COPY = [
    ('hero-sub', '지역·날짜별 달 위상·어두운 시간·촬영 설정.', 25),
    ('fv-note', '다른 지역이면 지역을 고르세요. 고른 지역은 이 기기에만 남습니다.', 37),
    ('guide-sub', '망원경 없이 시작하는 순서 · 각 단계 10분.', 26),
    ('glossary-extra', '암순응·노출·구경과 분해능·스태킹·시상·달빛 — 필요한 항목만 펼쳐 보세요.', 42),
    ('calc-help2', '두 값을 입력하고 「계산」을 누르면 나머지를 구합니다. 거리 지수 m − M = 5 log₁₀(d) − 5 (d는 파섹).', 68),
    ('lf-find-foot', '결과를 누르면 그 천체로 시선이 돌아가고, 가장자리 화살표가 방향을 안내합니다.', 44),
    ('nc-sub', '10초 요약을 1080×1350 그림 한 장으로. 이 기기에서 그려 인터넷 없이 저장.', 48),
    ('learn-sub', '초등부터 대학 심화까지 80단원, 천문 Q&A 100문항, 실험실 3종.', 40),
    ('learn-xlink', '제일 큰 블랙홀·별, 제일 밝은 별을 직접 그린 그림으로 견주어 봐요', 38),
    ('mn-manual', '한눈에 보는 기능 안내 · 30초 시작 — 지금 이 화면', 31),
]
copy_sum = sum(n for _, _, n in NEW_COPY)
OLD_PHRASES = [
    '지역과 날짜만 고르면', '지역을 골라 주세요', '망원경 없이 시작하는 순서입니다',
    '암순응, 노출 법칙, 구경과 분해능', '세 값 중 두 개를 입력하고', '화면 가장자리 화살표가 방향을 알려 줍니다',
    '그려 인터넷 없이도 저장됩니다', '직접 실험하고', '제일 큰 별 · 제일 밝은 별', '지금 보고 있는 이 화면',
]


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    ld = (ROOT / 'layout-desktop.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    gal = (ROOT / 'gallery.js').read_text(encoding='utf-8')
    learn = (ROOT / 'learn.js').read_text(encoding='utf-8')
    lp = (ROOT / 'learn-plus.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.231 (APP_PATCH 131 · RELEASE 39)',
       "const APP_PATCH = '146'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-22.5', "var VERSION = '2026-12-23.2'" in sw)
    ok('A3 styles.css — .md-stat min-width:0 · strong text-wrap:balance · .md-stats-exo grid-auto-rows:1fr · line-height 1.35',
       'padding: 8px 11px; min-width: 0; }' in css
       and 'text-wrap: balance; overflow-wrap: anywhere;' in css
       and '.md-stats-exo { grid-auto-rows: 1fr; }' in css
       and '.md-stats-exo .md-stat strong { line-height: 1.35; }' in css, '')
    ok('A4 layout-desktop.css — 외계행성 상세 minmax(170px,1fr)(3열) · 카드 is-exo 메타 2×2 격자',
       'html[data-layout="desktop"] .md-stats-exo { grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); }' in ld
       and 'html[data-layout="desktop"] .obj-card.is-exo .obj-meta { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 2px 10px; }' in ld, '')
    ok('A5 app.js — md-stats-exo 클래스 · 「필요 장비: 관측 불가」 · 카드 is-exo · 옛 값 사라짐',
       "o.group === 'exo' && o.exo ? ' md-stats-exo' : ''" in app
       and "stat('필요 장비', '관측 불가'," in app
       and '모항성 주변의 실제 하늘만 사진으로 보입니다.' in app
       and '관측 불가 (사진 · 연구 대상)' not in app
       and "(o.group === 'exo' ? ' is-exo' : '')" in app, '')
    ok('A6 gallery.js — isExo/isStar 분리 · exo host · 모항성 주변 하늘 로딩·캡션·제목·출처 · NASA 검색 건너뜀 · 실패 안내',
       'var isExo = !!(o.group === \'exo\' || base.group === \'exo\' || /외계행성/.test(String(type)));' in gal
       and 'var isStar = !isExo && (!!(o.kind === \'star\'' in gal
       and "exo: isExo, host: (base.exo && base.exo.host) || (o.exo && o.exo.host) || ''," in gal
       and "'모항성 주변 하늘 사진 불러오는 중…'" in gal
       and " + ' · 모항성 주변 실제 하늘 (' + h[1] + ')'" in gal
       and '모항성 주변 실제 하늘 (' in gal and '행성 자체는 보이지 않습니다' in gal
       and 'if (d.exo) return null;' in gal
       and '모항성 주변 사진을 불러오지 못해 성도로 대신 표시합니다.' in gal
       and '외계행성 자체는 보이지 않아 모항성 주변 별밭 사진을 불러옵니다' in gal, '')
    ok('A7 learn-plus.js 묶음 배지 자동 재계산 · learn.js 고등 단계 안내 11+8단원 · 옛 4+4 사라짐',
       "g.badge = (g.units || []).length + '단원';" in lp
       and '고등 — 공통과학(통합과학) 천문 영역 11단원 + 지구과학Ⅰ·Ⅱ 8단원' in learn
       and '천문 영역 4단원 + 지구과학Ⅰ·Ⅱ 4단원' not in learn, '')
    plain_idx = re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', '', idx)))
    plain_ns = re.sub(r'\s+', '', plain_idx)
    ok('A8 안내 문구 10차 — 10줄 새 문장 · 옛 문구 10개 사라짐',
       all(re.sub(r'\s+', '', t) in plain_ns for _, t, _ in NEW_COPY)
       and all(x not in idx for x in OLD_PHRASES),
       [x for x in OLD_PHRASES if x in idx][:4])
    ok('A9 index.html — 학습관 머리 「80단원 · 천문 Q&A 100문항 · 실험실 3종」',
       '초등부터 대학 심화까지 80단원, <b>천문 Q&amp;A 100문항</b>, 실험실 3종.' in idx, '')
    ok('A10 README 첫 절이 2026-12-21 14시 v3.227',
       readme.lstrip().startswith('## 2026-12-23 07시') and '「v3.236」' in readme[:8000], readme[:60])
    ok('A11 data-notices.js — v3.227 · 공지 197개 · 2026-12-21 생성',
       ntc.count('"v": "3.223"') == 1 and ntc.count('"v": "3.222"') == 1
       and re.search(r'생성 2026-12-23 · 208개', ntc) is not None and ntc.count('"i": ') == 208,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A12 %s 표기 v3.231' % f, '>PARALLAX v3.236</p>' in html)
    ok('A13 단일 파일판 — md-stats-exo · obj-card.is-exo · 모항성 주변 하늘 사진 · 80단원 · 판 v3.231 · APP_PATCH 131',
       'md-stats-exo' in single and "' is-exo' : ''" in single
       and '모항성 주변 하늘 사진 불러오는 중…' in single and '행성 자체는 보이지 않습니다' in single
       and '초등부터 대학 심화까지 80단원' in single
       and "APP_PATCH = '146'" in single and '>PARALLAX v3.236</p>' in single, '')
    ok('A14 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))


# ---------------------------------------------------------------- B. 외계행성 모달·갤러리 (390)
def part_exo(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.getAttribute('data-v')==='외계행성'); if(b) b.click(); }""")
    pg.wait_for_timeout(850)
    cs = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#catalogGrid .obj-card')].slice(0,6).map(e=>({n:(e.querySelector('.obj-name')||{}).innerText, cls:e.className,
       meta:(e.querySelector('.obj-meta')||{}).innerText.replace(/\\s+/g,' ')})))"""))
    ok('B1 390 외계행성 카드 — 맨 위 6장 모두 is-exo · 메타에 모항성·거리·공전·별자리',
       [c['n'] for c in cs] == ['케플러-186 f', '51 페가시 b', '프록시마 b', '트라피스트-1 e', '케플러-22 b', '트라피스트-1 f']
       and all('is-exo' in c['cls'] and '모항성' in c['meta'] and '공전' in c['meta'] for c in cs),
       [c['n'] + ':' + c['cls'] for c in cs[:3]])

    # 클릭 직후(로딩 전) 상태 — 같은 JS 호출 안에서 읽어 타이밍과 무관하게 확인
    init = J(pg.evaluate("""()=>{ const c=document.querySelector('#catalogGrid .obj-card'); c.click();
      const f=document.querySelector('#modalBody .sg'); const sk=f.querySelector('.sg-skel');
      return JSON.stringify({sk:f.querySelector('.sg-skel-txt').innerText.replace(/\\s+/g,' '), skHidden:sk.hidden,
        title:f.querySelector('.sg-title').innerText, credit:f.querySelector('.sg-credit').innerText}); }"""))
    ok('B2 외계행성 열자마자 — 「모항성 주변 하늘 사진 불러오는 중…」 · 캡션 「케플러-186 f · 모항성 주변 실제 하늘」 · 행성 자체는 보이지 않는다는 안내',
       init['sk'] == '모항성 주변 하늘 사진 불러오는 중…' and init['skHidden'] is False
       and init['title'] == '케플러-186 f · 모항성 주변 실제 하늘'
       and '외계행성 자체는 보이지 않아' in init['credit'], init)

    # 첫 사진이 뜰 때까지
    dl = None
    for _ in range(90):
        st = J(pg.evaluate("""()=>{ const f=document.querySelector('#modalBody .sg'); return JSON.stringify({l:+f.getAttribute('data-loaded')||0, t:f.querySelector('.sg-title').innerText, c:f.querySelector('.sg-credit').innerText}); }"""))
        if st['l'] >= 1:
            dl = st
            break
        pg.wait_for_timeout(100)
    ok('B3 첫 사진 — 제목 「케플러-186 f · 모항성 주변 실제 하늘 (…)」 · 출처 「… 모항성 좌표 기반 실제 촬영 — 행성 자체는 보이지 않습니다」',
       dl is not None and '모항성 주변 실제 하늘 (' in dl['t'] and '모항성 좌표 기반 실제 촬영' in dl['c']
       and '행성 자체는 보이지 않습니다' in dl['c'], dl)
    nasa = pg.evaluate("()=>performance.getEntriesByType('resource').filter(r=>/images-api\\.nasa\\.gov/.test(r.name)).length")
    ok('B4 외계행성은 NASA 텍스트 검색 건너뜀 — images-api.nasa.gov 요청 0', nasa == 0, nasa)

    md = J(pg.evaluate("""()=>{ const mb=document.getElementById('modalBody'); const ms=mb.querySelector('.md-stats');
      const stats=[...mb.querySelectorAll('.md-stat')].map(e=>{ const v=e.querySelector('strong'); const cs=getComputedStyle(v);
        return {h:Math.round(e.getBoundingClientRect().height*10)/10, lab:(e.querySelector('span')||{}).innerText||'', val:v.innerText,
          lines:Math.round(v.getBoundingClientRect().height/parseFloat(cs.lineHeight))}; });
      const labs=[...mb.querySelectorAll('.md-stat > span')].map(e=>e.innerText.trim());
      const vals=[...mb.querySelectorAll('.md-stat > strong')].map(e=>e.innerText.trim());
      const r=mb.getBoundingClientRect();
      return JSON.stringify({cls:ms.className, cols:getComputedStyle(ms).gridTemplateColumns, n:stats.length,
        hs:stats.map(s=>s.h), lines:stats.map(s=>s.lines), labs, vals,
        need:(labs.findIndex(l=>l==='필요 장비')>=0? vals[labs.indexOf('필요 장비')] : ''),
        txt:mb.innerText, over:Math.max(0, document.documentElement.scrollWidth-innerWidth)}); }"""))
    hs = md['hs']
    ok('B5 390 외계행성 상세 14칸 — md-stats-exo · 모두 같은 높이(최대−최소 ≤ 1px · ≥ 70px) · 2줄 값 3칸 이하 · 넘침 0',
       'md-stats-exo' in md['cls'] and md['n'] == 14 and (max(hs) - min(hs)) <= 1 and min(hs) >= 70
       and sum(1 for x in md['lines'] if x >= 2) <= 3 and md['over'] == 0,
       {'hs': hs, 'lines': md['lines'], 'over': md['over']})
    ok('B6 외계행성 상세 값 — 필요 장비 「관측 불가」 · 14개 항목(모항성…모항성이 보이는 시기) · 옛 「관측 불가 (사진 · 연구 대상)」 사라짐',
       md['need'] == '관측 불가' and '관측 불가 (사진 · 연구 대상)' not in md['txt']
       and md['labs'][0] == '모항성' and md['labs'][-1] == '모항성이 보이는 시기'
       and md['vals'][2] == '579광년' and md['vals'][4] == '129.9일' and md['vals'][11].count('★') == 5,
       {'need': md['need'], 'labs': md['labs'][:3] + md['labs'][-2:]})
    ok('B7 390 외계행성 모달 콘솔 오류 0', not errs, errs[:2])
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(300)
    ctx.close()

    # 레드라이트 모드
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.getAttribute('data-v')==='외계행성'); if(b) b.click(); }""")
    pg.wait_for_timeout(800)
    pg.evaluate("()=>{ const c=document.querySelector('#catalogGrid .obj-card'); if(c) c.click(); }")
    pg.wait_for_timeout(800)
    rd = J(pg.evaluate("""()=>{ const body=document.body.classList.contains('red'); const hs=[...document.querySelectorAll('#modalBody .md-stat')].map(e=>Math.round(e.getBoundingClientRect().height*10)/10);
      const f=document.querySelector('#modalBody .sg'); const sk=f.querySelector('.sg-skel-txt').innerText;
      return JSON.stringify({red:body, n:hs.length, eq:(Math.max(...hs)-Math.min(...hs))<=1, sk, over:Math.max(0, document.documentElement.scrollWidth-innerWidth)}); }"""))
    ok('B8 레드라이트 — body.red · 외계행성 모달 14칸 균일 · 넘침 0 · 콘솔 0',
       rd['red'] and rd['n'] == 14 and rd['eq'] and rd['over'] == 0 and not errs, rd)
    ctx.close()


# ---------------------------------------------------------------- C. 1280 데스크톱 — 모달 3열·카드 2×2
def part_desktop(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.getAttribute('data-v')==='외계행성'); if(b) b.click(); }""")
    pg.wait_for_timeout(850)
    cd = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#catalogGrid .obj-card')].slice(0,8).map(c=>{ const m=c.querySelector('.obj-meta'); const r=m.getBoundingClientRect();
      return {n:(c.querySelector('.obj-name')||{}).innerText, cls:c.className, disp:getComputedStyle(m).display, h:Math.round(r.height),
        spans:m.children.length, cols:getComputedStyle(m).gridTemplateColumns, ch:Math.round(c.getBoundingClientRect().height)}; }))"""))
    ok('C1 1280 외계행성 카드 — is-exo · 메타 2×2 격자 · 8장 모두 같은 높이(41px 전후) · 별자리 홀로 남지 않음',
       len(cd) == 8 and all('is-exo' in c['cls'] and c['disp'] == 'grid' and c['spans'] == 4 for c in cd)
       and len(set(c['h'] for c in cd)) == 1 and 36 <= cd[0]['h'] <= 46 and len(cd[0]['cols'].split()) == 2,
       cd[:2])
    pg.evaluate("()=>{ const c=document.querySelector('#catalogGrid .obj-card'); if(c) c.click(); }")
    pg.wait_for_timeout(1200)
    md = J(pg.evaluate("""()=>{ const mb=document.getElementById('modalBody'); const ms=mb.querySelector('.md-stats');
      const stats=[...mb.querySelectorAll('.md-stat')].map(e=>{ const v=e.querySelector('strong'); const cs=getComputedStyle(v);
        return {h:Math.round(e.getBoundingClientRect().height*10)/10, lines:Math.round(v.getBoundingClientRect().height/parseFloat(cs.lineHeight))}; });
      const cols=getComputedStyle(ms).gridTemplateColumns.split(' ').map(x=>Math.round(parseFloat(x)));
      return JSON.stringify({n:stats.length, cols, hs:stats.map(s=>s.h), lines:stats.map(s=>s.lines),
        over:Math.max(0, document.documentElement.scrollWidth-innerWidth), iw:innerWidth}); }"""))
    ok('C2 1280 외계행성 상세 — 3열(칸 폭 ≥ 175px) · 14칸 모두 같은 높이 · 2줄 이상 값 1칸 이하(전 5칸·최대 3줄) · 넘침 0',
       md['n'] == 14 and len(md['cols']) == 3 and min(md['cols']) >= 175 and (max(md['hs']) - min(md['hs'])) <= 1
       and sum(1 for x in md['lines'] if x >= 2) <= 1 and md['over'] == 0,
       {'cols': md['cols'], 'hs': md['hs'], 'lines': md['lines'], 'over': md['over']})
    ok('C3 1280 외계행성 모달 콘솔 오류 0 · 카드 넘침 0', not errs, errs[:2])
    pg.keyboard.press('Escape')
    ctx.close()

    # 360 모바일 — 가장 좁은 폭
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(360, 800), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.getAttribute('data-v')==='외계행성'); if(b) b.click(); }""")
    pg.wait_for_timeout(800)
    pg.evaluate("()=>{ const c=document.querySelector('#catalogGrid .obj-card'); if(c) c.click(); }")
    pg.wait_for_timeout(900)
    m360 = J(pg.evaluate("""()=>{ const mb=document.getElementById('modalBody'); const hs=[...mb.querySelectorAll('.md-stat')].map(e=>Math.round(e.getBoundingClientRect().height*10)/10);
      const vals=[...mb.querySelectorAll('.md-stat > strong')].map(e=>e.innerText);
      return JSON.stringify({n:hs.length, hs, need:vals[12], over:Math.max(0, document.documentElement.scrollWidth-innerWidth)}); }"""))
    ok('C4 360 외계행성 상세 — 14칸 모두 같은 높이 · 필요 장비 「관측 불가」 · 넘침 0 · 콘솔 0',
       m360['n'] == 14 and (max(m360['hs']) - min(m360['hs'])) <= 1 and m360['need'] == '관측 불가'
       and m360['over'] == 0 and not errs, m360)
    ctx.close()


# ---------------------------------------------------------------- D. 학습관 단원 수·머리 (390)
def part_learn(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const t=document.getElementById('learnTab-curriculum'); if(t) t.click(); }")
    pg.wait_for_timeout(1000)
    sub = pg.evaluate("()=>document.querySelector('#learn .section-head .section-sub').innerText.replace(/\\s+/g,' ').trim()")
    ok('D1 학습관 머리 — 「초등부터 대학 심화까지 80단원, 천문 Q&A 100문항, 실험실 3종.」',
       sub == '초등부터 대학 심화까지 80단원, 천문 Q&A 100문항, 실험실 3종.', sub)

    def groups(lv):
        pg.evaluate("(lv)=>{ const b=document.querySelector('.learn-level[data-level=\"'+lv+'\"]'); if(b) b.click(); }", lv)
        pg.wait_for_timeout(550)
        return J(pg.evaluate("""()=>{ const host=document.getElementById('learnUnits'); const out=[]; let cur={g:'',badge:'',n:0};
          [...host.children].forEach(k=>{ if(k.classList.contains('learn-group')){ if(cur.g) out.push(cur);
              cur={g:(k.querySelector('.lg-title,.learn-group-title,h3,h4')||{}).innerText||k.innerText.slice(0,20), badge:(k.querySelector('[class*=badge]')||{}).innerText||'', n:0}; }
            else if(k.classList.contains('learn-unit')) cur.n++; });
          if(cur.g) out.push(cur);
          return JSON.stringify({note:document.getElementById('learnLevelNote').innerText, n:host.querySelectorAll('.learn-unit').length, groups:out}); }"""))

    hi = groups('high')
    ok('D2 고등 — 묶음 배지 11단원(11개 단원)·8단원(8개) · 단계 안내 「공통과학 11단원 + 지구과학Ⅰ·Ⅱ 8단원」 · 19단원',
       [(g['badge'], g['n']) for g in hi['groups']] == [('11단원', 11), ('8단원', 8)] and hi['n'] == 19
       and hi['note'] == '고등 — 공통과학(통합과학) 천문 영역 11단원 + 지구과학Ⅰ·Ⅱ 8단원', hi)
    co = groups('college')
    ok('D3 대학 — 묶음 배지 16단원(16개)·11단원(11개) · 27단원 (실제 수와 일치)',
       [(g['badge'], g['n']) for g in co['groups']] == [('16단원', 16), ('11단원', 11)] and co['n'] == 27, co['groups'])
    allok = True
    detail = []
    for lv in ('elementary', 'middle', 'fusion'):
        d = groups(lv)
        detail.append((lv, d['n']))
        if d['n'] <= 0:
            allok = False
    ok('D4 초등 10 · 중등 12 · 융합 12단원 그대로 (80단원 합)', detail == [('elementary', 10), ('middle', 12), ('fusion', 12)] and allok, detail)
    ok('D5 학습관 콘솔 오류 0 · 390 넘침 0', not errs and pg.evaluate(OVER) == 0, errs[:2])
    ctx.close()


# ---------------------------------------------------------------- E. 안내 문구 10차 실제 화면
def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    got = J(pg.evaluate("""()=>{ const norm=s=>(s||'').replace(/\\s+/g,' ').trim();
      const all=(sel)=>[...document.querySelectorAll(sel)].map(e=>norm(e.innerText));
      const pick=(sel,kw)=>{ const x=all(sel).find(t=>t.includes(kw)); return x||''; };
      return JSON.stringify({
        'hero-sub': pick('.hero-sub','지역'),
        'fv-note': pick('.fv-txt span','지역'),
        'guide-sub': pick('#guide .section-sub','망원경 없이'),
        'glossary-extra': pick('.section-sub','암순응'),
        'calc-help2': pick('p.calc-help','거리 지수'),
        'lf-find-foot': pick('p.lf-find-foot','결과를 누르면'),
        'nc-sub': norm((document.getElementById('ncSub')||{}).innerText),
        'learn-sub': pick('#learn .section-sub','초등부터'),
        'learn-xlink': pick('.learn-xlink small','블랙홀'),
        'mn-manual': pick('.mn-row-txt small','한눈에 보는'),
      }); }"""))
    lens = {k: len(got.get(k, '')) for k, _, _ in NEW_COPY}
    bad = [(k, got.get(k, '')[:40], lens[k], w) for k, t, w in NEW_COPY if got.get(k) != t or lens[k] != w]
    ok('E1 안내 문구 10차 — 10줄 %d자(전 474자, 13.5%%↓) · 줄마다 새 문장·글자 수 일치' % copy_sum,
       len(bad) == 0 and sum(lens.values()) == copy_sum, bad[:3] or sum(lens.values()))
    ok('E2 옛 문구 10개 화면에 남지 않음',
       all(x not in pg.evaluate("()=>document.body.innerText") for x in ['지역과 날짜만 고르면', '세 값 중 두 개를 입력', '그려 인터넷 없이도 저장됩니다', '지금 보고 있는 이 화면']), [])
    ctx.close()


# ---------------------------------------------------------------- F. 오늘 밤 = 달력 22시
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
    # 구름: 예보가 왔으면 카드·달력 같은 %, 예보 연결 실패(이 환경에서 Open-Meteo 차단)면 달력은 「맑은 하늘 가정」으로 같은 기준
    if '%' in t['cloud']:
        cloud_word = t['cloud'].split('·')[-1].strip() if '·' in t['cloud'] else ''
        cloud_ok = ('구름 %s%%' % t['cloud'].split('%')[0]) in lab or (cloud_word and cloud_word in lab)
    else:
        cloud_ok = ('예보 연결 실패' in t['cloud']) and ('맑은 하늘 가정' in lab)
    ok('F1 「오늘 밤」 요약 카드 = 달력 오늘 칸(22시 기준) — 지수 %s점 · 달 %s%% · 달 없는 시간 %s분 · 구름 %s' % (t['num'], mpct, mmin, t['cloud']),
       ('관측 지수 %s점' % t['num']) in lab and ('달 %s%%' % mpct) in lab and dark_ok
       and cloud_ok and not errs,
       {'today': t, 'cal': lab})
    ctx.close()


# ---------------------------------------------------------------- G. 지켜진 것
def part_keep(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    chips = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#typeFilters .chip')].map(c=>Math.round(c.getBoundingClientRect().height)))"""))
    ok('G1 도감 갈래 칩 8개 44px 유지', len(chips) == 8 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips)})
    # 일반 천체(외계행성 아님) 갤러리는 기존 그대로 — 첫 사진과 「—」 아님
    pg.evaluate("""()=>{ const i=document.getElementById('catalogSearch')||document.querySelector('#catalog input[type=search]'); i.value='M31'; i.dispatchEvent(new Event('input',{bubbles:true})); }""")
    pg.wait_for_timeout(1000)
    pg.evaluate("()=>{ const c=document.querySelector('#catalogGrid .obj-card'); if(c) c.click(); }")
    pg.wait_for_timeout(300)
    init = J(pg.evaluate("""()=>{ const f=document.querySelector('#modalBody .sg'); return JSON.stringify({title:f.querySelector('.sg-title').innerText, credit:f.querySelector('.sg-credit').innerText, sk:f.querySelector('.sg-skel-txt').innerText}); }"""))
    ok('G2 일반 천체(M31) 갤러리는 기존 그대로 — 「사진 불러오는 중…」 · 모항성 주변 문구 없음 (외계행성 전용 문구는 외계행성에만)',
       init['sk'] == '사진 불러오는 중…' and '모항성 주변' not in (init['title'] + init['credit'])
       and '행성 자체는 보이지 않습니다' not in init['credit'], init)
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
            part_exo(br, base)
            part_desktop(br, base)
            part_learn(br, base)
            part_copy(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

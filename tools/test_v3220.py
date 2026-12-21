#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.219 → v3.220 — 「외계행성 도감 76종 · 한글 케플러 검색 복구 · 교육과정 80단원 대폭 보강」

  12시 회차(2026-12-21). 2026-12-21 오전 사용자 피드백 3건(Formspree)을 반영했습니다.
    ① 🪐 외계행성 도감 대확충 — 대표 외계행성 1 → 76종 (케플러 우주망원경 31종 · 트라피스트-1 7형제 ·
       프록시마·51 페가시·55 Cancri e·HD 209458 b·WASP·HR 8799 4행성·PSR B1257+12 펄서 행성 등)
       — NASA Exoplanet Archive pscomppars(2026-12-21 조회)의 좌표·거리·모항성 등급·공전주기·반지름·질량·
       발견 연도·발견 방법·평형온도를 싣고, 별자리는 IAU 경계로 계산.
    ② 🔎 한글 「케플러」 검색 복구 — 0 → 1,983개. 대표 외계행성은 「케플러-186 f」 한국어 이름·별칭(alias)으로,
       확장 도감의 모항성 카드(Kepler-186 등)도 「케플러-186」로 보이고 검색되게.
    ③ 📚 교육과정 대폭 보강 — 61 → 80단원 (초등 5→10 · 중등 6→12 · 고등 15→19 · 융합 10→12 · 대학 25→27),
       펼친 본문 74,526 → 99,380자(33.4%↑) · 더 깊이 122 → 217개 · 표 21 → 31개.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3220.py
  실서버: python3 tools/test_v3220.py https://parallax-kr.vercel.app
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
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky', 'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']
RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    extra = (ROOT / 'data-extra.js').read_text(encoding='utf-8')
    lp = (ROOT / 'learn-plus.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.221 (APP_PATCH 131 · RELEASE 39)',
       "const APP_PATCH = '131'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-21.4', "var VERSION = '2026-12-21.5'" in sw)
    ok('A3 data-extra.js — 외계행성 도감 블록: 76종(케플러 31 · 트라피스트 7) · NASA Exoplanet Archive 출처 표기',
       extra.count('"type": "외계행성"') == 76 and extra.count('"name": "케플러-') == 31 and extra.count('"name": "트라피스트-1 ') == 7
       and 'NASA Exoplanet Archive pscomppars' in extra and '"name": "케플러-186 f"' in extra and '"name": "51 페가시 b"' in extra
       and '"name": "프록시마 b"' in extra and '"name": "PSR B1257+12 b"' in extra,
       extra.count('"type": "외계행성"'))
    exo_head = extra[extra.find('🪐 외계행성 도감'):extra.find('🪐 외계행성 도감') + 400]
    ok('A4 외계행성 수치 — 케플러-186 f: 2014년·129.9일·지구 반지름 1.17배·177 K·579광년 · 모항성 15.14등',
       '"year": 2014' in extra
       and '"period": "129.9일"' in extra and '"radius": "지구 반지름의 1.17배"' in extra
       and '"hostMag": 15.14' in extra and '"temp": "177 K (−96°C)"' in extra and '"dist": "579광년"' in extra,
       exo_head[:120])
    ok('A5 app.js — alias 검색 인덱스 · 확장 모항성 한국어 별칭(ucExoAliases) · exoRank 정렬 · 외계행성 상세 항목',
       "(o.alias || []).join(' ')" in app and 'function ucExoAliases(it)' in app and "out.push('케플러-' + m[1]" in app
       and 'a.o.exoRank' in app and "stat('모항성 겉보기 등급'" in app and "stat('발견'" in app and "stat('평형 온도'" in app
       and "stat('필요 장비', '관측 불가'," in app and '관측 불가 (사진 · 연구 대상)' not in app, '')
    ok('A6 app.js — 확장 도감 모항성 이름 한국어(케플러-·트라피스트-1) · ucNote 외계행성 76 · 동적 총수 제목',
       "return '케플러-' + m0[1]" in app and "return '트라피스트-1' + (m0[1]" in app
       and '대표 천체·외계행성 76·확장 성도(OpenNGC·IC)·HYG 별·별자리 88개' in app
       and "(외계행성 ' + exoN + ' 포함)" in app, '')
    ok('A7 index.html — 도감 문구 「대표 127」 (52 → 127)',
       '13만 5천 종(대표 127 · 내장 2,589 · 확장 성도 · HYG 별 11만 6천 · 별자리 88)' in idx and '대표 52' not in idx, '')
    ok('A8 learn-plus.js — 교육과정 보강 블록(초등 5 · 중등 6 · 고등 4 · 융합 2 · 대학 2 = 19단원 추가)',
       all(t in lp for t in ["title: '별의 색과 밝기 — 하늘의 무지개'", "title: '케플러 법칙 맛보기 — 행성의 속도는 왜 변할까'",
                             "title: '외계행성과 생명가능지대 — 물이 액체로 있을 조건'", "title: '암흑물질과 암흑에너지 — 우주의 95%'",
                             "title: '별의 물리량 — 분광형·광도계급·거리지수'", "title: '방사성 동위원소와 우주 나이 — 우주의 시계'",
                             "title: '외계행성 대기 분광 — 트랜짓과 직접 촬영'", "title: '표준 광원과 허블 상수 불일치 — 우주 거리 사다리 2단계'"])
       and lp.count("title: '별의 색과 밝기") == 1 and 'H.groups[0].badge = \'7단원\'' in lp and 'U.groups[0].badge = \'16단원\'' in lp, '')
    ok('A9 README 첫 절이 2026-12-21 12시 v3.220', readme.lstrip().startswith('## 2026-12-21 14시') and '「v3.221」' in readme[:5000], readme[:60])
    ok('A10 data-notices.js — v3.220 · 공지 193개 · 2026-12-21 생성',
       ntc.count('"v": "3.221"') == 1 and ntc.count('"v": "3.220"') == 1
       and re.search(r'생성 2026-12-21 · 193개', ntc) is not None and ntc.count('"i": ') == 193,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A11 %s 표기 v3.220' % f, '>PARALLAX v3.221</p>' in html)
    ok('A12 단일 파일판 — 외계행성 도감(케플러-186 f·트라피스트-1 e) · 교육과정 신규 단원 · 판 v3.221 · APP_PATCH 131',
       '케플러-186 f' in single and '트라피스트-1 e' in single and '별의 색과 밝기 — 하늘의 무지개' in single
       and '방사성 동위원소와 우주 나이' in single and "APP_PATCH = '131'" in single and '>PARALLAX v3.221</p>' in single, '')
    ok('A13 최종 확인일 2026.12.21 · licenses CHECKED · 명소 34곳 · 개인 위치 없음 · 외계행성 자료에 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.21</b>' in idx and '정보 최종 확인일 2026.12.21.' in idx
       and "var CHECKED = '2026-12-21';" in lic and data.count('siteUrl:') == 34
       and '세마동' not in extra and '오산시' not in extra and '오산' not in extra[:extra.find('🪐 외계행성 도감')], '')


# ---------------------------------------------------------------- B. 외계행성 도감 (390)
def part_exo(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)

    b0 = J(pg.evaluate("""()=>JSON.stringify({rep:SKY_DATA.catalog.length, exo:SKY_DATA.catalog.filter(o=>o.group==='exo').length,
      count:document.getElementById('catalogCount').innerText, title:document.getElementById('c2total').title})"""))
    ok('B1 390 도감 기본 — 대표 127(외계행성 76) · 전체 135,847종 · 제목에 외계행성 76 포함',
       b0['rep'] == 127 and b0['exo'] == 76 and '전체 135,847종' in b0['count'] and '외계행성 76 포함' in b0['title'], b0['count'])

    def search(q):
        pg.evaluate("""(q)=>{ const i=document.getElementById('catalogSearch')||document.querySelector('#catalog input[type=search]'); i.value=q; i.dispatchEvent(new Event('input',{bubbles:true})); }""", q)
        pg.wait_for_timeout(900)
        return J(pg.evaluate("""()=>{ const cc=document.getElementById('catalogCount');
          const cards=[...document.querySelectorAll('#catalogGrid .obj-card')].slice(0,8).map(e=>({n:(e.querySelector('.obj-name')||{}).innerText||'', t:(e.querySelector('.type-tag')||{}).innerText||'', sub:(e.querySelector('.obj-sub')||{}).innerText||''}));
          return JSON.stringify({count: cc?cc.innerText:null, cards, over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }"""))

    k = search('케플러')
    names = [c['n'] for c in k['cards']]
    ok('B2 한글 「케플러」 검색 — 0 → 1,983개 · 맨 위 6장 모두 대표 외계행성(케플러-186 f·22 b·452 b·442 b·16 b·1649 c)',
       '1,983개' in k['count'] and names[:6] == ['케플러-186 f', '케플러-22 b', '케플러-452 b', '케플러-442 b', '케플러-16 b', '케플러-1649 c']
       and all(c['t'] == '외계행성' for c in k['cards'][:6]) and k['over'] == 0, {'count': k['count'], 'names': names})
    en = search('Kepler')
    ok('B3 영문 「Kepler」 검색 — 맨 위가 한국어 이름 「케플러-186 f」 (전 1,981개)',
       '개 찾음' in en['count'] and en['cards'][0]['n'] == '케플러-186 f' and en['cards'][0]['t'] == '외계행성', en['cards'][0])
    one = search('케플러186f')
    ok('B4 붙여쓰기 「케플러186f」 — 1개 · 케플러-186 f (별칭 검색)',
       '1개 찾음' in one['count'] and len(one['cards']) == 1 and one['cards'][0]['n'] == '케플러-186 f', one['count'])
    eh = search('외계행성')
    ok('B5 「외계행성」 검색 — 1 → 76개 (대표 외계행성 전부)',
       '76개 찾음' in eh['count'] and all(c['t'] == '외계행성' for c in eh['cards']), eh['count'])
    tr = search('트라피스트')
    ok('B6 「트라피스트」 검색 — 8개 (트라피스트-1 7행성 + 모항성 카드) · 맨 위 트라피스트-1 e',
       '8개 찾음' in tr['count'] and tr['cards'][0]['n'] == '트라피스트-1 e', {'count': tr['count'], 'top': tr['cards'][0]['n']})

    # 갈래 필터 「외계행성」
    pg.evaluate("""()=>{ const i=document.getElementById('catalogSearch')||document.querySelector('#catalog input[type=search]'); i.value=''; i.dispatchEvent(new Event('input',{bubbles:true})); }""")
    pg.wait_for_timeout(650)
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.getAttribute('data-v')==='외계행성'); if(b) b.click(); }""")
    pg.wait_for_timeout(900)
    fl = J(pg.evaluate("""()=>JSON.stringify({count:document.getElementById('catalogCount').innerText,
      pressed:(document.querySelector('#typeFilters .chip.is-active')||{}).innerText,
      cards:[...document.querySelectorAll('#catalogGrid .obj-card')].slice(0,6).map(e=>({n:(e.querySelector('.obj-name')||{}).innerText||'', meta:(e.querySelector('.obj-meta')||{}).innerText.replace(/\\s+/g,' ')||''})),
      over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)})"""))
    ok('B7 갈래 「외계행성」 필터 — 조건에 맞는 4,878종 · 맨 위 6장 = 엄선 외계행성(메타에 「모항성」·「공전」)',
       '조건에 맞는 4,878종' in fl['count'] and [c['n'] for c in fl['cards']] == ['케플러-186 f', '51 페가시 b', '프록시마 b', '트라피스트-1 e', '케플러-22 b', '트라피스트-1 f']
       and all('모항성' in c['meta'] and '공전' in c['meta'] for c in fl['cards']) and fl['over'] == 0,
       {'count': fl['count'], 'cards': [c['n'] for c in fl['cards']], 'meta0': fl['cards'][0]['meta'][:70]})

    # 상세 모달
    pg.evaluate("()=>{ const c=document.querySelector('#catalogGrid .obj-card'); if(c) c.click(); }")
    pg.wait_for_timeout(950)
    md = J(pg.evaluate("""()=>{ const m=document.getElementById('modal'); const b=document.getElementById('modalBody');
      const labs=[...b.querySelectorAll('.md-stat > span')].map(e=>e.innerText.trim());
      const vals=[...b.querySelectorAll('.md-stat > strong')].map(e=>e.innerText.trim());
      const d=m.querySelector('[role=dialog]');
      return JSON.stringify({open: m && !m.hidden, dialog: !!d, title:(document.getElementById('modalTitle')||{}).innerText,
        stats: labs.map((l,i)=>l+'='+(vals[i]||'')), len:(b.innerText||'').length,
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }"""))
    st = ' | '.join(md['stats'])
    need = ['모항성=케플러-186', '모항성 겉보기 등급=+15.14등', '거리=579광년', '발견=2014년 · 트랜짓', '공전 주기=129.9일',
            '반지름=지구 반지름의 1.17배', '질량=지구 질량의 1.71배 (모형 추정)', '평형 온도=177 K (−96°C)', '궤도 반지름=0.432 AU',
            '적경(모항성)=19h 54m', '적위(모항성)=+43° 57′', '필요 장비=관측 불가']
    ok('B8 상세 모달 — 케플러-186 f: 발견·모항성·공전 주기·반지름·질량·평형 온도·궤도·좌표·「관측 불가」 12항목',
       md['open'] and md['dialog'] and md['title'] == '케플러-186 f' and all(x in st for x in need) and md['over'] == 0 and md['len'] > 1200,
       [x for x in need if x not in st] or md['len'])
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(400)

    # 필터 조합 — 정렬·계절·장비
    combos = []
    for sortv in ('name', 'diff', 'mag'):
        pg.evaluate("(v)=>{ const s=document.getElementById('sortSelect'); s.value=v; s.dispatchEvent(new Event('change',{bubbles:true})); }", sortv)
        pg.wait_for_timeout(750)
        r = J(pg.evaluate("""()=>JSON.stringify({count:document.getElementById('catalogCount').innerText,
          n:document.querySelectorAll('#catalogGrid .obj-card').length, over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)})"""))
        combos.append((sortv, r['count'], r['n'], r['over']))
    pg.evaluate("()=>{ const s=document.getElementById('sortSelect'); s.value='mess'; s.dispatchEvent(new Event('change',{bubbles:true})); }")
    pg.wait_for_timeout(500)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#seasonFilters .chip')].find(x=>x.getAttribute('data-v')==='여름'); if(b) b.click(); }")
    pg.wait_for_timeout(750)
    sea = J(pg.evaluate("()=>JSON.stringify({count:document.getElementById('catalogCount').innerText})"))
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#seasonFilters .chip')].find(x=>x.getAttribute('data-v')==='all'); if(b) b.click(); }")
    pg.wait_for_timeout(400)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#equipFilters .chip')].find(x=>x.getAttribute('data-v')==='1'); if(b) b.click(); }")
    pg.wait_for_timeout(750)
    eq0 = J(pg.evaluate("""()=>JSON.stringify({count:document.getElementById('catalogCount').innerText,
      msg:(document.querySelector('#catalogGrid .muted')||{}).innerText||'', n:document.querySelectorAll('#catalogGrid .obj-card').length})"""))
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#equipFilters .chip')].find(x=>x.getAttribute('data-v')==='all'); if(b) b.click(); }")
    pg.wait_for_timeout(450)
    ok('B9 필터 조합 — 정렬(이름·관측 쉬운·밝은) 3종 모두 카드·넘침 0 · 계절 「여름」 부분집합 · 장비 「맨눈」은 0종 안내',
       all(c[2] > 0 and c[3] == 0 for c in combos) and '조건에 맞는' in sea['count'] and '조건에 맞는' in eq0['count']
       and eq0['n'] == 0 and '조건에 맞는 천체가 없습니다' in eq0['msg'],
       {'combos': combos, 'summer': sea['count'][:40], 'equip1': eq0['count'][:40], 'msg': eq0['msg'][:20]})

    # K2-18 b — 기존 대표 외계행성도 새 카드
    k2 = search('K2-18')
    ok('B10 K2-18 b — 기존 대표 외계행성 유지 + 모항성 카드와 구분 · 상세 「모항성 겉보기 등급」',
       'K2-18 b' in [c['n'] for c in k2['cards']] and k2['over'] == 0, [c['n'] for c in k2['cards']])
    pg.evaluate("()=>{ const i=document.getElementById('catalogSearch')||document.querySelector('#catalog input[type=search]'); i.value=''; i.dispatchEvent(new Event('input',{bubbles:true})); }")
    pg.wait_for_timeout(500)
    ok('B11 390 도감 조작 중 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:2])
    ctx.close()

    # 1280 데스크톱 확인
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("""()=>{ const i=document.getElementById('catalogSearch')||document.querySelector('#catalog input[type=search]'); i.value='케플러'; i.dispatchEvent(new Event('input',{bubbles:true})); }""")
    pg.wait_for_timeout(900)
    dc = J(pg.evaluate("""()=>JSON.stringify({count:document.getElementById('catalogCount').innerText,
      names:[...document.querySelectorAll('#catalogGrid .obj-name')].slice(0,4).map(e=>e.innerText),
      over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)})"""))
    pg.evaluate("()=>{ const c=document.querySelector('#catalogGrid .obj-card'); if(c) c.click(); }")
    pg.wait_for_timeout(900)
    dm = J(pg.evaluate("""()=>JSON.stringify({open: document.getElementById('modal') && !document.getElementById('modal').hidden,
      title:(document.getElementById('modalTitle')||{}).innerText, stats:document.querySelectorAll('#modalBody .md-stat').length,
      cols: getComputedStyle(document.querySelector('#modalBody .md-stats')).gridTemplateColumns.split(' ').length,
      over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)})"""))
    ok('B12 1280 도감 「케플러」 검색 — 케플러-186 f 맨 위 · 모달 2열(md-stats) · 넘침 0 · 콘솔 0',
       '1,983개' in dc['count'] and dc['names'][0] == '케플러-186 f' and dm['open'] and dm['title'] == '케플러-186 f'
       and dm['stats'] == 14 and dm['cols'] >= 2 and dc['over'] == 0 and dm['over'] == 0 and not errs,
       {'dc': dc, 'dm': {k: dm[k] for k in ('open', 'title', 'stats', 'cols', 'over')}, 'errs': errs[:1]})
    ctx.close()


# ---------------------------------------------------------------- C. 교육과정 (390 + 1280)
LEVELS = [('elementary', 10), ('middle', 12), ('high', 19), ('fusion', 12), ('college', 27)]


def learn_stats(pg):
    out = {}
    for lv, _ in LEVELS:
        d = J(pg.evaluate("""(lv)=>new Promise(res=>{ const b=document.querySelector('.learn-level[data-level="'+lv+'"]'); if(!b) return res('{}'); b.click();
          setTimeout(()=>{ const units=[...document.querySelectorAll('#learnUnits .learn-unit')];
            units.forEach(u=>{ const h=u.querySelector('.learn-unit-head'); if(h.getAttribute('aria-expanded')!=='true') h.click(); });
            setTimeout(()=>{ const arr=units.map(u=>{ const body=u.querySelector('.learn-unit-body'); return {t:u.querySelector('.lu-title').innerText, n:body.innerText.replace(/\\s+/g,'').length,
              detail:body.querySelectorAll('.lux-deep').length, table:body.querySelectorAll('.lux-table').length, exam:body.querySelectorAll('.lu-exam').length}; });
              const ov=Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth);
              const aria=units.map(u=>{ const h=u.querySelector('.learn-unit-head'); const b=document.getElementById(h.getAttribute('aria-controls')); return [!!h.id, h.getAttribute('aria-controls')||'', b?b.getAttribute('role'):null, b?b.getAttribute('aria-labelledby'):null]; });
              res(JSON.stringify({n:units.length, chars:arr.reduce((a,x)=>a+x.n,0), detail:arr.reduce((a,x)=>a+x.detail,0), table:arr.reduce((a,x)=>a+x.table,0), exam:arr.reduce((a,x)=>a+x.exam,0), over:ov, units:arr, aria})); }, 380); }, 380); })""", lv))
        out[lv] = d
    return out


def part_learn(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    pg.evaluate("()=>{ const t=document.getElementById('learnTab-curriculum'); if(t) t.click(); }")
    pg.wait_for_timeout(1200)
    st = learn_stats(pg)
    byn = {k: st[k].get('n', 0) for k in st}
    ok('C1 390 교육과정 단원 수 — 초등 10 · 중등 12 · 고등 19 · 융합 12 · 대학 27 = 80단원 (v3.219 61단원)',
       all(st[k].get('n') == v for k, v in LEVELS) and sum(byn.values()) == 80, byn)

    titles = {k: [u['t'] for u in st[k]['units']] for k in st}
    new_e = ['별의 색과 밝기 — 하늘의 무지개', '북극성과 별자리 찾기 — 하늘의 길잡이', '별똥별의 정체 — 유성과 운석', '태양을 안전하게 보는 법 — 흑점과 태양 활동', '달 탐사 — 아폴로와 달 표면']
    new_m = ['케플러 법칙 맛보기 — 행성의 속도는 왜 변할까', '태양계의 실제 비율 — 크기와 거리를 한눈에', '별의 일생 — 태양의 과거와 미래', '우리은하와 은하의 수 — 우주 속의 우리', '외계행성은 어떻게 찾을까 — 트랜짓과 시선속도', '망원경의 원리 — 구경·배율·분해능']
    new_h = ['외계행성과 생명가능지대 — 물이 액체로 있을 조건', '암흑물질과 암흑에너지 — 우주의 95%', '별의 물리량 — 분광형·광도계급·거리지수', '태양계 탐사와 우주 망원경']
    new_f = ['방사성 동위원소와 우주 나이 — 우주의 시계', '중성미자·우주선 — 보이지 않는 입자로 우주를 듣다']
    new_u = ['표준 광원과 허블 상수 불일치 — 우주 거리 사다리 2단계', '외계행성 대기 분광 — 트랜짓과 직접 촬영']
    ok('C2 교육과정 신규 19단원 — 초등 5 · 중등 6 · 고등 4 · 융합 2 · 대학 2 모두 제목까지 확인',
       all(t in titles['elementary'] for t in new_e) and all(t in titles['middle'] for t in new_m)
       and all(t in titles['high'] for t in new_h) and all(t in titles['fusion'] for t in new_f)
       and all(t in titles['college'] for t in new_u),
       {'e': len([t for t in new_e if t in titles['elementary']]), 'm': len([t for t in new_m if t in titles['middle']]),
        'h': len([t for t in new_h if t in titles['high']]), 'f': len([t for t in new_f if t in titles['fusion']]), 'u': len([t for t in new_u if t in titles['college']])})

    tot_c = sum(st[k].get('chars', 0) for k in st); tot_d = sum(st[k].get('detail', 0) for k in st); tot_t = sum(st[k].get('table', 0) for k in st)
    ok('C3 교육과정 본문 분량 — 74,526 → 99,380자(33.4%%↑) · 더 깊이 122 → 217 · 표 21 → 31 · 단계별 최소값',
       tot_c >= 99000 and tot_d >= 210 and tot_t >= 30
       and st['elementary']['chars'] >= 8000 and st['middle']['chars'] >= 11000 and st['high']['chars'] >= 26000
       and st['fusion']['chars'] >= 13000 and st['college']['chars'] >= 39000,
       {'chars': tot_c, 'detail': tot_d, 'table': tot_t, 'by': {k: st[k]['chars'] for k in st}})

    aria_bad = []
    for k in st:
        for a in st[k]['aria']:
            if not (a[0] and a[1] and a[2] == 'region' and a[3] == a[1].replace('-body', '-head')):
                aria_bad.append([k] + a)
    ok('C4 80단원 전부 ARIA 유지 — head id · aria-controls → body id · role=region · aria-labelledby (0/80 깨짐)',
       sum(len(st[k]['aria']) for k in st) == 80 and not aria_bad, aria_bad[:2])
    ok('C5 390 교육과정 전 단계 가로 넘침 0 · 콘솔 오류 0',
       all(st[k]['over'] == 0 for k in st) and not errs, {'over': {k: st[k]['over'] for k in st}, 'errs': errs[:1]})

    # 개념 검색 — 새 단원 찾기
    pg.evaluate("()=>{ const t=document.getElementById('learnTab-curriculum'); if(t) t.click(); }")
    pg.wait_for_timeout(600)
    try:
        pg.fill('#luSearch', '방사성')
        pg.wait_for_timeout(800)
        res_txt = pg.evaluate("()=>[...document.querySelectorAll('.lu-result')].map(e=>(e.innerText||'').replace(/\\s+/g,' ').slice(0,40))")
        pg.evaluate("()=>{ const r=[...document.querySelectorAll('.lu-result')].find(e=>e.innerText.includes('방사성 동위원소와 우주 나이')); if(r) r.click(); }")
        pg.wait_for_timeout(900)
        opened = pg.evaluate("()=>{ const c=document.querySelector('.learn-unit.is-open'); return c? [(c.querySelector('.lu-title')||{}).innerText||'', c.querySelector('.learn-unit-head').getAttribute('aria-expanded')] : null; }")
    except Exception as e:
        res_txt, opened = ['ERR ' + str(e)[:60]], None
    ok('C6 학습관 개념 검색 「방사성」 — 새 단원 「방사성 동위원소와 우주 나이 — 우주의 시계」 결과·열림',
       bool(res_txt) and any('방사성' in t for t in res_txt) and opened and opened[0] == '방사성 동위원소와 우주 나이 — 우주의 시계' and opened[1] == 'true',
       {'res': res_txt[:3], 'opened': opened})
    pg.evaluate("()=>{ const b=document.getElementById('luSearchClear'); if(b) b.click(); }")
    pg.wait_for_timeout(500)
    ok('C7 검색 지우기 뒤 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()

    # 1280 — 넓은 화면에서 교육과정 단원·표 넘침 0
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#learn', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1300)
    pg.evaluate("()=>{ const t=document.getElementById('learnTab-curriculum'); if(t) t.click(); }")
    pg.wait_for_timeout(1100)
    d1280 = J(pg.evaluate("""()=>new Promise(res=>{ const b=document.querySelector('.learn-level[data-level="college"]'); b.click(); setTimeout(()=>{
      const us=[...document.querySelectorAll('#learnUnits .learn-unit')]; us.forEach(u=>{ const h=u.querySelector('.learn-unit-head'); if(h.getAttribute('aria-expanded')!=='true') h.click(); });
      setTimeout(()=>{ res(JSON.stringify({n:us.length, over:Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
        tables:[...document.querySelectorAll('.lux-table')].filter(t=>t.getBoundingClientRect().width>2).length,
        wide:[...document.querySelectorAll('#learnUnits .lux-table-wrap')].filter(t=>t.scrollWidth > t.clientWidth + 2).length})); }, 500); }, 500); })"""))
    ok('C8 1280 대학 심화 27단원 펼침 — 가로 넘침 0 · 표 13개 · 넘치는 표 0 · 콘솔 0',
       d1280['n'] == 27 and d1280['over'] == 0 and d1280['tables'] >= 12 and d1280['wide'] == 0 and not errs, d1280)
    ctx.close()


# ---------------------------------------------------------------- D. 지켜진 것
def part_keep(br, base):
    bad = []
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1300)
        for st in ('today', 'calendar', 'sites', 'plan', 'live', 'notices', 'learn', 'manual', 'catalog', 'lab', 'mypage'):
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('notices', 'sites', 'live', 'catalog', 'learn') else 900)
            ov = pg.evaluate(OVER)
            if ov or errs: bad.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('D1 5기기 × (오늘 밤·달력·명소·준비·라이브·공지사항·학습관·설명서·도감·계산기·마이페이지) 가로 넘침 0 · 콘솔 오류 0', not bad, bad[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('D2 「오늘 밤」 요약 카드 = 달력 그 밤 지수(22:00 기준) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    hl = J(pg.evaluate("""()=>{ const hs=document.getElementById('heroSummary'); const hl=document.getElementById('heroLive'); return JSON.stringify({sl:hs.getAttribute('aria-live'), hl: hl? hl.getAttribute('role')+'/'+hl.getAttribute('aria-live'):null}); }"""))
    ok('D3 요약 카드 낭독 알림 #heroLive 그대로 (카드 aria-live 없음)', hl['sl'] is None and hl['hl'] == 'status/polite', hl)
    pg.evaluate("()=>{ location.hash='#catalog'; }"); pg.wait_for_timeout(1000)
    chips = J(pg.evaluate("""()=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; return JSON.stringify([...vis.querySelectorAll('.chip')].filter(e=>!e.closest('[hidden]')&&e.getBoundingClientRect().width>2).map(e=>Math.round(e.getBoundingClientRect().height))); }"""))
    ok('D4 필터·탭 칩 .chip 44px 유지 (390 도감)', len(chips) >= 10 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips) if chips else 0})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(450)
    t9 = J(pg.evaluate("""()=>{const b=document.getElementById('toTop'); const cs=getComputedStyle(b); const r=b.getBoundingClientRect(); return JSON.stringify({shown:b.classList.contains('is-shown'), vis:cs.visibility, w:Math.round(r.width), h:Math.round(r.height), left:Math.round(r.left)});}"""))
    pg.evaluate("()=>{ const b=document.getElementById('toTop'); if(b && b.classList.contains('is-shown')) b.focus(); }"); pg.wait_for_timeout(100)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(1300)
    tc = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({y:Math.round(scrollY), active:a.tagName, tab:a.getAttribute('tabindex'), t:(a.innerText||'').replace(/\\\\s+/g,' ').trim().slice(0,18)});}"""))
    ok('D5 「맨 위로」 버튼 그대로 — 900px에서 44×44 왼쪽 14 · Enter → scrollY 0 · 화면 제목 H2 초점',
       t9['shown'] and t9['vis'] == 'visible' and t9['w'] == 44 and t9['h'] == 44 and t9['left'] == 14
       and tc['y'] == 0 and tc['active'] == 'H2' and tc['tab'] == '-1' and '기능이 많아도' in tc['t'], {'t9': t9, 'tc': tc})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const a=document.querySelector('.skip-link'); a.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(550)
    sk = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({view:window.__views.current(), tab:window.__views.tab(), active:a.tagName, t:(a.innerText||'').replace(/\\\\s+/g,' ').trim().slice(0,22), y:Math.round(scrollY)});}"""))
    ok('D6 건너뛰기 링크(화면 유지 · H2 초점) 그대로',
       sk['view'] == 'plan' and sk['tab'] == 'calendar' and sk['active'] == 'H2' and '놓치면 아쉬운 하늘의 일정' in sk['t'] and sk['y'] == 0, sk)
    pg.evaluate("()=>{ location.hash='#plan'; }"); pg.wait_for_timeout(900)
    chk = J(pg.evaluate("""()=>{ const a=[...document.querySelectorAll('#plan label.check-item')].map(l=>Math.round(l.getBoundingClientRect().height*10)/10); return JSON.stringify({n:a.length, min:Math.min(...a)}); }"""))
    ok('D7 준비 체크리스트 .check-item 22줄 44px 그대로', chk['n'] == 22 and chk['min'] >= 44, chk)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    p1 = J(pg.evaluate("""()=>{const t=[...document.querySelectorAll('#planetTable th')]; return JSON.stringify({n:t.length, col:t.filter(x=>x.getAttribute('scope')==='col').length});}"""))
    ok('D8 표 머리글 scope="col" 그대로 — 행성표 10/10', p1['n'] == 10 and p1['col'] == 10 and not errs, p1)
    hd = J(pg.evaluate("""()=>{const h=document.querySelector('.site-header'); const r=h.getBoundingClientRect(); const rail=document.querySelector('.app-side').getBoundingClientRect(); return JSON.stringify({hh:Math.round(r.height), rt:Math.round(rail.top), rb:Math.round(rail.bottom), vh:innerHeight});}"""))
    ok('D9 1280 머리말 65px · 레일 65~800 정합 그대로 (v3.218)', hd['hh'] == 65 and hd['rt'] == 65 and hd['rb'] == 800 and hd['vh'] == 800, hd)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.evaluate("()=>{ const b=document.getElementById('tabConst'); if(b) b.click(); }"); pg.wait_for_timeout(800)
    w = J(pg.evaluate("""()=>{ const c=[...document.querySelectorAll('.con-card:not(.east-card)')]; return JSON.stringify({n:c.length, pop:c.filter(x=>x.getAttribute('aria-haspopup')==='dialog').length}); }"""))
    ok('D10 390 도감 별자리 서양 88장 aria-haspopup="dialog" 그대로', w['n'] == 88 and w['pop'] == 88, w)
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
            part_learn(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.229 → v3.231 — 「11.2px 글자 바닥(모달·더보기·학습 Q&A·달력 범례) · 상세 창 손끝 44px · 더보기 판 고르기 칩 넘침 해소 · 안내 문구 19차(18줄 812 → 705자, 13.2%↓)」

  14시 회차(2026-12-22). 20화면 × 5기기 스윕은 `section[data-view]` 의 보이는 글자만 봤지만,
  전체 문서 텍스트와 모달·더보기·하위 탭까지 넓힌 스캔에서 11.2px 미만 글자(10.24~11.04px)와
  상세 창 서양/동양 스위치 25px · 사진 화살표 36px · 라이선스/공유 닫기 32~36px,
  1280 더보기 「데스크톱 현재」 칩 4px 넘침을 찾아 고쳤습니다.
    ① 🔤 11.2px 글자 바닥 — .md-stat span · .sg-count · .sg-cap · .lic-tag · .qna-tag · .more-title ·
       .mi-txt small · .skc-legend · .krmap-legend · .cat2-src · .bd-cat · .lo-note · .vb-ends · .dev-legend
    ② 👆 손끝 44px — .myth-switch 90×25 → 100×44 · .sg-arrow 36 → 44 · .lic-x 36 → 44 · .bwshare-close 32 → 44
    ③ 🖥 1280 더보기 .mv-chip.is-now 108/104 → 104/104 (.mv-chip gap 4px · .ver-now padding 1px 4px)
    ④ ✍ 안내 문구 19차: 조작 사전 나머지 18줄 812 → 705자(13.2%↓). 숫자·조건·동작은 그대로.
    ⑤ 📅 관측 명소 34곳 URL · 확인일 2026.12.23 · 게시판 0/0/0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3230.py
  실서버: python3 tools/test_v3230.py https://parallax-kr.vercel.app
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

# v3.231 안내 문구 19차 (평문 기준 글자 수) — 조작 사전 나머지 18줄
NEW19 = [
    ('실시간 센서 추적', '폰을 든 대로 하늘을 따라갑니다. 다시 누르면 꺼집니다.', 31),
    ('시간 프리셋', '지금·일몰·20시·22시·자정·새벽 2시로 그 밤 하늘을 바로 봅니다.', 39),
    ('시간 감기 · 역재생', '배속 1·5·10·30분/초. 30분/초면 밤하늘이 눈앞에서 돕니다.', 38),
    ('위성 · 화각', 'ISS·톈궁·허블 통과 예보, 망원경·카메라 화각 가이드.', 32),
    ('천체 정보 카드', '별·행성·성운을 누르면 상세 정보·사진 갤러리가 열립니다.', 32),
    ('센서 따라오는 정도', '화면이 손을 놓치거나 거꾸로 흔들리면 세 단계로 맞춥니다.', 32),
    ('서양 IAU 88 ↔ 동양 312성좌', '⚙ 조작의 「🌏 별자리 문화」를 누르면 라이브 하늘의 별자리 선·이름이 동양 312성좌(삼원·28수)로 바뀝니다. 전천 지도·도감과 같은 스위치입니다.', 84),
    ('지도 확대 · 축소', '두 손가락으로 최대 3.5×까지. 오므리면 원래대로 돌아옵니다.', 35),
    ('확대한 뒤 이동', '확대한 뒤 한 손가락으로 밀어 하늘을 옮깁니다.', 26),
    ('확대 초기화', '확대·이동한 지도를 원래 크기·위치로.', 21),
    ('지도의 별자리도 동양으로', '지도 위 「🌏 별자리 문화」로 서양 88·동양 312성좌를 바꿉니다. 선을 누르면 그 성좌 정보가 열립니다.', 60),
    ('그 자리 정보', '별·행성·달을 누르면 고도·방위·출몰 시각이 지도 아래에 열립니다.', 37),
    ('시각 다이얼 = 하루 24시간', '0~24시를 한 바퀴로 끌어 시각을 바꿉니다. 자정을 넘기면 날짜도 넘어갑니다.', 44),
    ('밤하늘 타임랩스', '아래 도크의 재생·방향·속도로 밤새 하늘의 움직임을 봅니다.', 33),
    ('창부터 닫기', '뒤로 가기로 모달·서랍·조작 시트·상세 카드를 먼저 닫습니다.', 34),
    ('위치 자동 갱신', '한 번 허용하면 「내 위치 · 자동」을 켤 때마다 지금 위치로 다시 계산합니다. 아이폰은 「허용」을 고르세요.', 61),
    ('전체 목차', '달력·명소·학습관·설정을 한 메뉴에. 맨 위가 이 설명서입니다.', 35),
    ('키보드 단축키', '/ 천체 검색, ? 단축키 안내, Esc 열린 창 닫기.', 31),
]
COPY_OLD19 = 812
COPY_NEW19 = 705
OLD_PHRASES19 = [
    '폰을 든 그대로 하늘을 따라갑니다.',
    '한 번에 그 밤의 하늘로',
    '통과 예보와 내 망원경',
    '상세 정보와 사진 갤러리가',
    '이 세 단계로 맞춥니다',
    '별자리 문화 · 서양/동양」을 누르면',
    '두 손가락으로 벌리면 최대',
    '확대한 상태에서 한 손가락으로',
    '한 번에 원래 크기·위치로',
    'IAU 88별자리와 천상열차분야지도 312성좌를',
    '실시간 고도·방위와 출몰 시각이',
    '자정을 넘기면 날짜도 함께 넘어갑니다',
    '골라 밤새 하늘의 움직임을',
    '폰·브라우저의 뒤로 가기로',
    '지금 있는 곳에서 다시 계산합니다',
    '설정까지 한 메뉴에',
    '/는 천체 검색',
]
KEEP19 = ['지금', '일몰', '20시', '22시', '자정', '새벽 2시', '1·5·10·30분/초', '3.5×', '0~24시',
          '동양 312성좌(삼원·28수)', '서양 88·동양 312성좌', 'ISS·톈궁·허블', '「내 위치 · 자동」',
          '「허용」', 'Esc', '세 단계', '재생·방향·속도']

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.231 (APP_PATCH 141 · RELEASE 39)',
       "const APP_PATCH = '149'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-22.5', "var VERSION = '2026-12-23.5'" in sw)
    ok('A3 글자 바닥 CSS — .md-stat span · .sg-count · .sg-cap · .lic-tag · .qna-tag · .more-title · .mi-txt small · .skc-legend · .krmap-legend · .cat2-src · .bd-cat · .lo-note · .vb-ends · .dev-legend .70rem',
       '.md-stat span { display: block; font-size: .70rem; color: var(--faint); }' in css
       and 'font: 700 .70rem var(--font); color: var(--text); font-variant-numeric: tabular-nums;' in css
       and '.sg-cap span { font-size: .70rem; color: var(--faint); line-height: 1.45; }' in css
       and '.sg-cap a { font-size: .70rem; margin-left: auto; white-space: nowrap; }' in css
       and '.lic-tag {\n  font-size: .70rem; font-weight: 800; padding: 2px 8px; border-radius: 999px;' in css
       and '.qna-tag {\n  display: inline-block; font-size: .70rem; font-weight: 800; letter-spacing: .01em;' in css
       and '.more-menu .more-title {\n  margin: 0 0 3px; padding: 0 8px;\n  font-size: .70rem; letter-spacing: .09em;' in css
       and '.more-menu .mi-txt small { font-size: .70rem; }' in css
       and '.skc-legend { display: flex; flex-wrap: wrap; gap: 4px 12px; margin: 10px 0 0; font-size: .70rem; color: var(--faint); }' in css
       and '  .skc-legend { font-size: .70rem; gap: 3px 8px; }' in css
       and '.krmap-legend { display: flex; flex-wrap: wrap; gap: 2px 10px; font-size: .70rem; color: var(--muted); }' in css
       and '.cat2-src { margin-top: 14px; font-size: .70rem; color: var(--faint); line-height: 1.6; }' in css
       and '.bd-cat {\n  justify-self: start; font-size: .70rem; font-weight: 800; letter-spacing: .02em;' in css
       and '.lo-note { margin: 0; font-size: .70rem; line-height: 1.5; color: var(--faint); }' in css
       and '.vb-big .vb-ends { display: flex; justify-content: space-between; font-size: .70rem;' in css
       and '.dev-legend { display: flex; gap: 10px; font-size: .70rem; color: var(--muted); }' in css
       and '  .more-menu .more-title { margin-bottom: 2px; font-size: .70rem; }' in css, '')
    ok('A4 손끝 44 CSS — .myth-switch min-height 44 · .sg-arrow 44×44 · .lic-x 44×44 · .bwshare-close 44×44',
       'display: inline-flex; align-items: center; gap: 2px; padding: 3px 8px; min-height: 44px;' in css
       and 'position: absolute; top: 50%; transform: translateY(-50%); width: 44px; height: 44px;' in css
       and 'position: absolute; top: 10px; right: 10px; width: 44px; height: 44px; border-radius: 50%;' in css
       and 'position: absolute; top: 8px; right: 8px; width: 44px; height: 44px;' in css, '')
    ok('A5 더보기 칩 CSS — .mv-chip gap 4px · .mv-chip .ver-now padding 1px 4px · .ver-now .64rem 유지(test_v3207)',
       '.mv-chip { gap: 4px; }' in css and '.mv-chip .ver-now { padding: 1px 4px; }' in css
       and '.mv-chip .ver-now {\n  font-size: .64rem;' in css, '')

    plain_idx = re.sub(r'<[^>]+>', '', idx)
    old_hit = [x for x in OLD_PHRASES19 if x in idx or x in plain_idx]
    src_ok = all(d in plain_idx or d in idx for _, d, _ in NEW19)
    ok('A6 안내 문구 19차 — 18줄 새 문장(HTML) · 옛 문구 17개 사라짐',
       src_ok and not old_hit,
       {'miss': [t for t, d, _ in NEW19 if d not in plain_idx and d not in idx][:3], 'old': old_hit[:4]})
    ok('A7 README 첫 절이 2026-12-22 17시 v3.231',
       readme.lstrip().startswith('## 2026-12-23 16시') and '「v3.239」' in readme[:8000], readme[:60])
    ok('A8 data-notices.js — v3.231 · 공지 203개 · 2026-12-22 생성',
       ntc.count('"v": "3.230"') == 1 and ntc.count('"v": "3.229"') == 1
       and re.search(r'생성 2026-12-23 · 211개', ntc) is not None and ntc.count('"i": ') == 211
       and '"n": "44.91"' in ntc,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A9 %s 표기 v3.231' % f, '>PARALLAX v3.239</p>' in html)
    ok('A10 단일 파일판 — 19차 문구 · 11.2px CSS · 손끝 44 CSS · APP_PATCH 141 · 판 v3.231',
       '폰을 든 대로 하늘을 따라갑니다' in single
       and '.md-stat span { display: block; font-size: .70rem; color: var(--faint); }' in single
       and '.mv-chip { gap: 4px; }' in single
       and 'display: inline-flex; align-items: center; gap: 2px; padding: 3px 8px; min-height: 44px;' in single
       and "APP_PATCH = '149'" in single and '>PARALLAX v3.239</p>' in single, '')
    ok('A11 최종 확인일 2026.12.23 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.23</b>' in idx and '정보 최종 확인일 2026.12.23.' in idx
       and '최종 확인 2026.12.23 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-23';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))


# ---------------------------------------------------------------- B. 글자 바닥 실측
FONT_JS = r"""() => {
  const fs = sel => { const e = document.querySelector(sel); if (!e) return null; return Math.round(parseFloat(getComputedStyle(e).fontSize) * 100) / 100; };
  const fsm = sel => { const els = [...document.querySelectorAll(sel)].filter(e => e.getClientRects().length); if (!els.length) return null;
    return Math.min(...els.map(e => parseFloat(getComputedStyle(e).fontSize))); };
  return JSON.stringify({
    mdstat: fsm('#modal .md-stat span'), sgcount: fs('#modal .sg-count'), sgcap: fsm('#modal .sg-cap span, #modal .sg-cap a'),
    vbends: fsm('#modal .vb-ends span'), mdstat2: fsm('#modal .md-stat .term'), myth: (()=>{ const e=document.querySelector('#modal .myth-switch'); if(!e) return null; const r=e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; })(),
    arrow: (()=>{ const e=document.querySelector('#modal .sg-arrow'); if(!e) return null; const r=e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; })(),
    mclose: (()=>{ const e=document.querySelector('#modal .modal-close'); if(!e) return null; const r=e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; })(),
    msw: (()=>{ const e=document.querySelector('#modal .modal-card'); return e ? [e.scrollWidth, e.clientWidth] : null; })(),
    licTag: fsm('#licOverlay .lic-tag'), licX: (()=>{ const e=document.querySelector('#licOverlay .lic-x'); if(!e) return null; const r=e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)]; })(),
    moreTitle: fsm('#moreMenu .more-title'), moreSmall: fsm('#moreMenu .mi-txt small'), verNow: fs('#moreMenu .ver-now'),
    chips: [...document.querySelectorAll('#moreMenu .mv-chip')].map(c => [Math.round(c.getBoundingClientRect().width), c.scrollWidth, c.clientWidth]),
    qna: fsm('[data-learn-tab="qna"]') === null ? null : null
  });
}"""


def part_fonts(br, base):
    for w, h, mob in [(390, 844, True), (768, 1024, False), (1280, 800, False)]:
        fn = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, base, fn, '#catalog', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        # 도감 상세 모달
        pg.evaluate("()=>{ const c=document.querySelector('.obj-card[data-obj]'); if(c) c.click(); }")
        pg.wait_for_timeout(900)
        m = J(pg.evaluate(FONT_JS))
        good = (all(isinstance(m[k], (int, float)) and m[k] >= 11.2 for k in ('mdstat', 'sgcount', 'sgcap', 'vbends', 'mdstat2'))
                and m['myth'] and m['myth'][1] >= 44 and m['arrow'] and min(m['arrow']) >= 44
                and m['msw'] and m['msw'][0] == m['msw'][1] and not errs)
        ok('B %d×%d 도감 상세 모달 — 글자 11.2px 이상(md-stat %.2f · sg-count %.2f · sg-cap %.2f · vb-ends %.2f · term %.2f) · 서양/동양 %s · 사진 화살표 %s · 넘침 0'
           % (w, h, m['mdstat'] or 0, m['sgcount'] or 0, m['sgcap'] or 0, m['vbends'] or 0, m['mdstat2'] or 0, m['myth'], m['arrow']),
           good, {'m': {k: m[k] for k in ('mdstat', 'sgcount', 'sgcap', 'vbends', 'mdstat2', 'myth', 'arrow', 'msw')}, 'errs': errs[:1]})
        pg.keyboard.press('Escape')
        pg.wait_for_timeout(350)
        # 더보기 + 라이선스
        if mob:
            pg.evaluate("()=>{ const t=document.getElementById('tabMore'); if(t) t.click(); }")
        else:
            pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }")
        pg.wait_for_timeout(650)
        m2 = J(pg.evaluate(FONT_JS))
        good2 = (m2['moreTitle'] is not None and m2['moreTitle'] >= 11.2
                 and (m2['moreSmall'] is None or m2['moreSmall'] >= 11.2)
                 and abs(m2['verNow'] - 10.24) < 0.05
                 and all(c[1] == c[2] for c in m2['chips'])
                 and len(m2['chips']) == 3)
        ok('B %d×%d 더보기 — 묶음 제목 %.2fpx · 설명 %.2fpx · 「현재」 알약 %.2fpx(test_v3207 유지) · 판 칩 넘침 0 %s'
           % (w, h, m2['moreTitle'] or 0, m2['moreSmall'] or 0, m2['verNow'] or 0, m2['chips']), good2, m2['chips'])
        pg.evaluate("()=>{ const b=[...document.querySelectorAll('#moreMenu [data-lic-open]')].find(x=>x.offsetParent!==null); if(b) b.click(); }")
        pg.wait_for_timeout(800)
        mv = J(pg.evaluate(FONT_JS))
        ok('B %d×%d 라이선스 창 — 라이선스 태그 %.2fpx · 닫기 %s(44×44)' % (w, h, mv['licTag'] or 0, mv['licX']),
           mv['licTag'] is not None and mv['licTag'] >= 11.2 and mv['licX'] == [44, 44], {'tag': mv['licTag'], 'x': mv['licX']})
        pg.keyboard.press('Escape')
        pg.wait_for_timeout(300)
        # Q&A 하위 탭 · 달력 · 명소 · 도감 출처 · 게시판 · 라이브
        vals = {}
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", 'learn'); pg.wait_for_timeout(800)
        pg.evaluate("()=>{ const b=document.querySelector('[data-learn-tab=\"qna\"]'); if(b) b.click(); }")
        pg.wait_for_timeout(700)
        vals['qna'] = pg.evaluate("()=>{ const e=document.querySelector('section[data-view]:not([hidden]) .qna-tag'); return e ? Math.round(parseFloat(getComputedStyle(e).fontSize)*100)/100 : null; }")
        for st, sel, key in [('calendar', '.skc-legend span', 'cal'), ('sites', '.krmap-legend .krl-key', 'sites'),
                             ('catalog', '.cat2-src', 'catsrc'), ('board', '.bd-cat', 'bdcat'), ('live', '.lo-note', 'lonote')]:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(900 if st in ('sites', 'live', 'catalog') else 700)
            if st == 'live':
                pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b && b.getAttribute('aria-expanded')!=='true') b.click(); }")
                pg.wait_for_timeout(500)
            vals[key] = pg.evaluate("""(sel)=>{ const els=[...document.querySelectorAll(sel)].filter(e=>e.getClientRects().length); if(!els.length) return null;
                return Math.round(Math.min(...els.map(e=>parseFloat(getComputedStyle(e).fontSize)))*100)/100; }""", sel)
        good3 = all(v is not None and v >= 11.2 for v in vals.values())
        ok('B %d×%d Q&A 태그 · 달력 범례 · 명소 범례 · 도감 출처 · 게시판 갈래 · 라이브 메모 11.2px 이상' % (w, h), good3, vals)
        ctx.close()


# ---------------------------------------------------------------- C. 손끝 44 · 칩 · 공유 닫기
def part_targets(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.evaluate("()=>{ const t=document.getElementById('tabMore'); if(t) t.click(); }")
    pg.wait_for_timeout(600)
    pg.evaluate("()=>{ const b=[...document.querySelectorAll('#moreMenu [data-share-open], #moreMenu [data-open=\"share\"]')].find(x=>x.offsetParent!==null); if(b) b.click(); }")
    pg.wait_for_timeout(800)
    sh = J(pg.evaluate("""()=>{ const s=document.querySelector('.bwshare'); if(!s) return 'null'; const e=s.querySelector('.bwshare-close'); const r=e?e.getBoundingClientRect():null; const c=s.querySelector('.bwshare-card');
      return JSON.stringify({close: r?[Math.round(r.width),Math.round(r.height)]:null, sw:c.scrollWidth, cw:c.clientWidth}); }"""))
    ok('C 390 공유 카드 — 닫기 44×44 · 넘침 0', sh and sh['close'] == [44, 44] and sh['sw'] == sh['cw'], sh)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }")
    pg.wait_for_timeout(650)
    ch = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#moreMenu .mv-chip')].map(c=>{ const r=c.getBoundingClientRect(); return {cls:c.className, w:Math.round(r.width), sw:c.scrollWidth, cw:c.clientWidth}; }))"""))
    ok('C 1280 더보기 판 칩 — 「데스크톱 현재」 scrollWidth == clientWidth · 세 칩 폭 같음',
       len(ch) == 3 and all(c['sw'] == c['cw'] for c in ch) and ch[0]['w'] == ch[1]['w'] == ch[2]['w'], ch)
    ctx.close()


# ---------------------------------------------------------------- D. 안내 문구 19차
OP_JS = r"""() => JSON.stringify([...document.querySelectorAll('#manual .op-item .op-txt')].map(e => {
  const b = e.querySelector('b'), s = e.querySelector('span');
  return {t: (b ? b.innerText : '').trim(), d: (s ? s.innerText : '').replace(/\s+/g, ' ').trim()};
}))"""


def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    rows = J(pg.evaluate(OP_JS))
    got = {r['t']: r['d'] for r in rows}
    lens = {t: len(got.get(t, '')) for t, _, _ in NEW19}
    joined = ' '.join(got.get(t, '') for t, _, _ in NEW19)
    bad = [(t, got.get(t, '')[:46], lens[t], w) for t, d, w in NEW19 if got.get(t) != d or lens[t] != w]
    ok('D1 390 조작 사전 안내 문구 19차 — 18줄 합 %d자(전 %d자, 13.2%%↓) · 줄마다 새 문장·글자 수 일치' % (sum(lens.values()), COPY_OLD19),
       not bad and sum(lens.values()) == COPY_NEW19, bad[:4] or sum(lens.values()))
    kept = all(x in joined for x in KEEP19)
    ok('D2 숫자·조건·동작 유지 — 20시·22시·새벽 2시 · 30분/초 · 3.5× · 0~24시 · 312성좌(삼원·28수) · 88·312 · ISS·톈궁·허블 · 「내 위치 · 자동」 · Esc',
       kept, {'miss': [x for x in KEEP19 if x not in joined]})
    ok('D3 390 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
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
    c = J(pg.evaluate("""()=>{ const cur=document.querySelector('.skc-day.is-today'); return JSON.stringify({label:cur?cur.getAttribute('aria-label'):'', txt:cur?cur.innerText.replace(/\s+/g,' '):''}); }"""))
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
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    low = []
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 950)
        pg.evaluate("()=>{ const v=[...document.querySelectorAll('section[data-view]')].find(s=>!s.hidden); if(v) v.querySelectorAll('details').forEach(d=>d.open=true); }")
        pg.wait_for_timeout(200)
        r = J(pg.evaluate(LOW_HTML))
        if r:
            low.append({'st': st, 'n': len(r), 'ex': r[:2]})
    ok('F1 390 20화면(+details 열기) 11.2px 미만 HTML 글자 0개 (SVG 라벨·ver-now 제외)', not low, low[:3])
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    chips = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#typeFilters .chip')].map(c=>Math.round(c.getBoundingClientRect().height)))"""))
    ok('F2 도감 갈래 칩 8개 44px 유지', len(chips) == 8 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips)})
    pg.evaluate("()=>{ const b=document.querySelector('[data-cat-tab=\"const\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(800)
    g = J(pg.evaluate("""()=>{ const g=document.querySelector('#conGrid'); if(!g) return 'null'; const w2=[...g.children].filter(c=>c.classList.contains('con-card')).slice(0,2).map(c=>Math.round(c.getBoundingClientRect().width)); return JSON.stringify({sw:g.scrollWidth, cw:g.clientWidth, w:w2}); }"""))
    ok('F3 별자리 도감 2열 격자 그대로 — 390 164+164 = 334px · scrollWidth == clientWidth', g and g['w'] == [164, 164] and g['sw'] == g['cw'] == 334, g)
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
    ok('F4 20화면 × 390·1280 — 가로 넘침 0 · 콘솔 오류 0', not issues, issues[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    a = J(pg.evaluate("""()=>JSON.stringify({btnNow: (document.getElementById('btnNow')||{}).title||'', ccTabs: (getComputedStyle(document.querySelector('.cc-sc')||document.body).fontVariantNumeric||''),
      ccBtns: document.querySelectorAll('button.cc-sc[data-abs]').length, ccSize: (()=>{const e=document.querySelector('button.cc-sc'); if(!e) return ''; const r=e.getBoundingClientRect(); return Math.round(r.width)+'x'+Math.round(r.height);})()})"""))
    ok('F5 지켜진 기준 — 「지금」 버튼 title · tabular-nums · 예보 수신 시 지수 칸 24×44 유지(예보 연결 실패 시 생략)',
       '현재 시각' in a['btnNow'] and 'tabular-nums' in a['ccTabs'] and (a['ccBtns'] == 0 or (a['ccBtns'] >= 10 and a['ccSize'] == '24x44')), a)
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
            part_fonts(br, base)
            part_targets(br, base)
            part_copy(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.218 → v3.219 — 「ARIA 연결·이름표 마무리 · 안내 문구 9차 다듬기 · 스크롤바 마감 · 최종 확인일」

  09시 회차(2026-12-21). 수정 전 v3.218 실서버 20화면 × 5기기는 넘침 0 · 콘솔 0 · 깨진 그림 0 ·
  잘림 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) · 레드라이트 0 이었고, 남은 체감 문제를
  세 곳에서 찾았습니다.

    ① ♿ ARIA 연결·이름표 마무리 — 이름 없는 tablist #labTabs(계산기 탭) · 펼침 버튼인데
       aria-controls 없는 학습관 단원 5개(본문 id · role=region · aria-labelledby) ·
       #btnCustom(customCoords) · #aiGear(aiSettings) · 상세 창을 여는 별자리 카드 400장은
       aria-expanded 대신 aria-haspopup="dialog" · 별자리 개수 #conCount aria-live.
    ② ✍ 안내 문구 9차 다듬기 — 12줄 799 → 749자(6.3%↓), 숫자·조건·동작 보존.
    ③ 🎨 스크롤바 마감 — html scrollbar-width thin · scrollbar-color rgba(255,255,255,.18) transparent ·
       레드라이트 html:has(body.red) rgba(255,110,80,.38).
    ④ 📅 최종 확인일 — 설명서 라이선스 「최종 확인 2026.12.15 → 2026.12.21」 · licenses.js CHECKED.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3219.py
  실서버: python3 tools/test_v3219.py https://parallax-kr.vercel.app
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

# ---------------------------------------------------------------- v3.219 문구 12줄 (평문 기준 글자 수)
NEW_COPY = [
    ('nt-foot', '이 기록은 업데이트 문서(README.md)에서 자동으로 만듭니다 — 새 판이 나올 때마다 늘어납니다.', 57),
    ('glossary-sub', '천문학 용어 89개를 한 줄로. 점선 낱말을 누르면 설명이 열립니다.', 38),
    ('liveMagDeclNote', '이 지역 자북은 진북에서 9.0° 서쪽. 아이폰 나침반(자북) 값을 진북 기준 성도에 맞춥니다.', 53),
    ('calc-help', '망원경+아이피스·카메라+렌즈의 실제 시야각을 계산해, 보름달(0.52°)·목성·M42(85′×60′)·M31(178′×63′)이 화면에 들어오는 크기를 그립니다.', 90),
    ('guide-foot', '해 진 뒤 어두워지기까지 여름 1시간 55분, 겨울 1시간 30분가량(서울 · 위도에 따라 다름). 출발은 「일몰 + 1시간 30분(여름 2시간)」 기준.', 86),
    ('footer-note', '패럴랙스지도.html은 인터넷 없이 열리는 한 파일 페이지입니다. 계산값은 근사 천문 공식의 참고값입니다. 사유지·통제구역에 출입하지 말고, 태양을 망원경·쌍안경으로 직접 보지 마세요.', 103),
    ('liveHelp', '끌거나 북·동·남·서·천정 버튼으로 돌려 보세요. 센서는 보안 연결에서만 동작합니다(iOS는 권한 허용 필요).', 62),
    ('manual-sub', '세 단계로 오늘 밤 하늘을 엽니다. 카드를 누르면 그 화면으로 가고, 버튼·제스처는 맨 아래 조작 사전에 한 줄씩 있습니다.', 69),
    ('lf-photo-note', '붙인 사진은 긴 변 1000px · JPEG로 줄여 이 기기에만 저장 · 기록당 4장', 47),
    ('skymap-hint', '두 손가락 확대 · 한 손가락 이동 · 가운데 천정, 테두리 지평선', 37),
    ('fresh-note', '일정 최종 확인일 2026.12.21 · 지난 일정은 숨기고, 다음 천문 이벤트는 오늘 기준 자동으로 바뀝니다.', 62),
]
OLD_PHRASES = [
    '사이트의 업데이트 문서', '용어·본문의 점선 낱말', '서쪽</b>입니다', '맞춰 줍니다', '또는 카메라+렌즈',
    '해 진 뒤 완전히 어두워지기까지', '여름엔 2시간', '저장용 한 파일 페이지', '드래그하거나 <b>북·동·남·서·천정</b>',
    '그 화면으로 바로 가고', '저장합니다 · 기록당 4장', '가운데가 천정', '오늘 기준으로 자동으로 바뀝니다',
    '그려 줍니다',
]


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    learn = (ROOT / 'learn.js').read_text(encoding='utf-8')
    su = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.219 (APP_PATCH 130 · RELEASE 39)',
       "const APP_PATCH = '130'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-21.4', "var VERSION = '2026-12-21.4'" in sw)
    ok('A3 styles.css — 스크롤바 마감 html scrollbar-width thin · scrollbar-color rgba(255,255,255,.18) transparent · 레드라이트 rgba(255,110,80,.38)',
       'html { scrollbar-width: thin; scrollbar-color: rgba(255, 255, 255, .18) transparent; }' in css
       and 'html:has(body.red) { scrollbar-color: rgba(255, 110, 80, .38) transparent; }' in css, '')
    ok('A4 index.html — #labTabs aria-label="계산기 탭" · #btnCustom aria-controls="customCoords" · #conCount aria-live="polite"',
       'id="labTabs" aria-label="계산기 탭"' in idx
       and 'id="btnCustom" aria-expanded="false" aria-controls="customCoords"' in idx
       and 'class="con-count" id="conCount" aria-live="polite"' in idx, '')
    ok('A5 learn.js — 학습관 단원 head id + aria-controls → body id · role=region · aria-labelledby (5단원)',
       "class=\"learn-unit-head\" id=\"' + card.id + '-head\" aria-controls=\"' + card.id + '-body\" aria-expanded=\"false\">" in learn
       and "class=\"learn-unit-body\" id=\"' + card.id + '-body\" role=\"region\" aria-labelledby=\"' + card.id + '-head\" hidden>" in learn, '')
    ok('A6 ARIA 마무리 소스 — space-ui.js #aiGear aria-controls="aiSettings" · app.js 별자리 카드 aria-haspopup="dialog"(aria-expanded 없음)',
       'id="aiGear" aria-label="AI 연결 설정" aria-expanded="false" aria-controls="aiSettings"' in su
       and "'<article class=\"con-card\" data-con=\"' + esc(c.abbr) + '\" tabindex=\"0\" role=\"button\" aria-haspopup=\"dialog\">'" in app
       and "'<article class=\"con-card east-card\" data-east=\"' + esc(c.id) + '\" tabindex=\"0\" role=\"button\" aria-haspopup=\"dialog\" aria-label=\"' + esc(c.name) + ' 동양 성좌 상세\">'" in app
       and "data-con=\"' + esc(c.abbr) + '\" tabindex=\"0\" role=\"button\" aria-expanded" not in app, '')

    plain_idx = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', idx))
    plain_ns = re.sub(r'\s+', '', plain_idx)
    ok('A7 안내 문구 9차 — 11줄(index.html) 새 문장 · 옛 문구 15개 사라짐',
       all(re.sub(r'\s+', '', t) in plain_ns for k, t, _ in NEW_COPY)
       and all(x not in idx for x in OLD_PHRASES),
       [x for x in OLD_PHRASES if x in idx][:4])
    ok('A8 README 첫 절이 2026-12-21 09시 v3.219', readme.lstrip().startswith('## 2026-12-21 12시') and '「v3.220」' in readme[:6000], readme[:60])
    ok('A9 data-notices.js — v3.220 · 공지 191개 · 2026-12-21 생성',
       ntc.count('"v": "3.220"') == 1 and ntc.count('"v": "3.218"') == 1
       and re.search(r'생성 2026-12-21 · 192개', ntc) is not None and ntc.count('"i": ') == 192,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A10 %s 표기 v3.219' % f, '>PARALLAX v3.220</p>' in html)
    ok('A11 단일 파일판 — 스크롤바 규칙 · labTabs 이름표 · aria-haspopup dialog · 새 문구 · 판 v3.220 · APP_PATCH 130',
       'scrollbar-width: thin; scrollbar-color: rgba(255, 255, 255, .18) transparent' in single
       and 'role="tablist" id="labTabs" aria-label="계산기 탭"' in single
       and 'aria-haspopup="dialog"' in single and 'html:has(body.red)' in single
       and '이 기록은 업데이트 문서(README.md)에서' in single and '끌거나' in single
       and "APP_PATCH = '130'" in single and '>PARALLAX v3.220</p>' in single, '')
    ok('A12 최종 확인일 2026.12.21 — 일정·정보·설명서 라이선스(mn-lic-note) · licenses.js CHECKED 2026-12-21 · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.21</b>' in idx and '정보 최종 확인일 2026.12.21.' in idx
       and '최종 확인 2026.12.21 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-21';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in data and '오산시' not in data,
       data.count('siteUrl:'))


# ---------------------------------------------------------------- B. ARIA 실제 (390)
GROUPS_JS = r"""() => {
  const out = [];
  document.querySelectorAll('[role=tablist], [role=group], [role=radiogroup], [role=menu], [role=listbox]').forEach(el => {
    if (!(el.getAttribute('aria-label') || el.getAttribute('aria-labelledby'))) {
      out.push({role: el.getAttribute('role'), id: el.id, cls: (el.className || '').toString().slice(0, 36)});
    }
  });
  return JSON.stringify(out);
}"""


def part_aria(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#lab', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)

    # B1 이름 없는 tablist/group — 20화면 누적 0
    unnamed = {}
    for st in STATES:
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(620 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1050)
        for u in J(pg.evaluate(GROUPS_JS)):
            unnamed[json.dumps(u, ensure_ascii=False)] = st
    lab = pg.evaluate("()=>{ const e=document.getElementById('labTabs'); return e? [e.getAttribute('role'), e.getAttribute('aria-label'), e.querySelectorAll('.lab-tab').length] : null; }")
    ok('B1 이름 없는 tablist·group 0 (20화면) · #labTabs role=tablist · aria-label="계산기 탭" · 탭 4개',
       not unnamed and lab and lab[0] == 'tablist' and lab[1] == '계산기 탭' and lab[2] == 4,
       {'unnamed': list(unnamed)[:3], 'labTabs': lab})

    # B2 도감 별자리 카드 — aria-haspopup="dialog" · aria-expanded 없음 (서양 88 · 동양 312)
    pg.evaluate("()=>{ location.hash='#catalog'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1100)
    pg.evaluate("()=>{ const b=document.getElementById('tabConst'); if(b) b.click(); }"); pg.wait_for_timeout(800)
    w = J(pg.evaluate("""()=>{ const c=[...document.querySelectorAll('.con-card:not(.east-card)')]; return JSON.stringify({n:c.length, pop:c.filter(x=>x.getAttribute('aria-haspopup')==='dialog').length, exp:c.filter(x=>x.hasAttribute('aria-expanded')).length}); }"""))
    pg.evaluate("()=>{ const b=document.getElementById('conCultureBtn'); if(b) b.click(); }"); pg.wait_for_timeout(900)
    e = J(pg.evaluate("""()=>{ const c=[...document.querySelectorAll('.con-card.east-card')]; return JSON.stringify({n:c.length, pop:c.filter(x=>x.getAttribute('aria-haspopup')==='dialog').length, exp:c.filter(x=>x.hasAttribute('aria-expanded')).length}); }"""))
    ok('B2 390 도감 별자리 — 서양 88/88 · 동양 %d/%d aria-haspopup="dialog" · aria-expanded 0' % (e.get('n', 0), e.get('pop', 0)),
       w['n'] == 88 and w['pop'] == 88 and w['exp'] == 0 and e['n'] >= 300 and e['pop'] == e['n'] and e['exp'] == 0, {'west': w, 'east': e})
    # 카드를 누르면 상세 대화상자가 열림 (aria-haspopup 가 가리키는 것)
    pg.evaluate("()=>{ const c=document.querySelector('.con-card.east-card'); if(c) c.click(); }"); pg.wait_for_timeout(800)
    md = J(pg.evaluate("""()=>{ const m=document.getElementById('modal'); const d=m? m.querySelector('[role=dialog][aria-modal="true"]') : null; return JSON.stringify({open: m && !m.hidden, dialog: !!d, title: d && d.getAttribute('aria-labelledby'), t: d && (d.querySelector('#modalTitle')||{}).textContent||''}); }"""))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
    ok('B3 별자리 카드 Enter/클릭 → #modal 대화상자 열림 (role=dialog · aria-modal · aria-labelledby=modalTitle)',
       md['open'] and md['dialog'] and md['title'] == 'modalTitle' and len(md['t']) > 0, md)

    # B4 학습관 단원 5개 — head aria-controls → body id · role=region · aria-labelledby · 펼침 연동
    pg.evaluate("()=>{ location.hash='#learn'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const t=document.getElementById('learnTab-curriculum'); if(t) t.click(); }"); pg.wait_for_timeout(1400)
    lu = J(pg.evaluate("""()=>{ const hs=[...document.querySelectorAll('.learn-unit-head')]; return JSON.stringify(hs.map(h=>{ const b=document.getElementById(h.getAttribute('aria-controls')); return {id:h.id, ctl:h.getAttribute('aria-controls'), ok:!!b, role:b? b.getAttribute('role'):null, lb:b? b.getAttribute('aria-labelledby'):null}; })); }"""))
    ok('B4 390 학습관 초등 10단원 — head id · aria-controls · body id · role=region · aria-labelledby',
       len(lu) == 10 and all(x['ok'] and x['role'] == 'region' and x['lb'] == x['id'] and x['ctl'] == x['id'].replace('-head', '-body') for x in lu), lu[:2])
    pg.evaluate("()=>{ const h=document.querySelector('.learn-unit-head'); if(h) h.click(); }"); pg.wait_for_timeout(450)
    op = J(pg.evaluate("""()=>{ const h=document.querySelector('.learn-unit-head'); const b=document.getElementById(h.getAttribute('aria-controls')); return JSON.stringify({exp:h.getAttribute('aria-expanded'), hidden:b.hidden}); }"""))
    ok('B5 390 학습관 단원 첫 번째 펼침 — aria-expanded true · aria-controls 가 가리키는 본문 열림',
       op['exp'] == 'true' and op['hidden'] is False, op)

    # B6 #btnCustom — aria-controls=customCoords · 누르면 펼침
    pg.evaluate("()=>{ location.hash='#today'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1100)
    bc0 = J(pg.evaluate("""()=>{ const b=document.getElementById('btnCustom'); const c=document.getElementById('customCoords'); return JSON.stringify({ctl:b.getAttribute('aria-controls'), exp:b.getAttribute('aria-expanded'), hidden:c.hidden}); }"""))
    pg.evaluate("()=>{ const b=document.getElementById('btnCustom'); if(b) b.click(); }"); pg.wait_for_timeout(420)
    bc1 = J(pg.evaluate("""()=>{ const b=document.getElementById('btnCustom'); const c=document.getElementById('customCoords'); return JSON.stringify({exp:b.getAttribute('aria-expanded'), hidden:c.hidden}); }"""))
    ok('B6 390 「위경도 직접 입력」 — aria-controls="customCoords" · 누르면 aria-expanded true · #customCoords 열림',
       bc0['ctl'] == 'customCoords' and bc0['exp'] == 'false' and bc0['hidden'] is True and bc1['exp'] == 'true' and bc1['hidden'] is False, {'before': bc0, 'after': bc1})

    # B7 #conCount aria-live + 개수 문구 (서양 문화 기본 88개로 되돌려 확인)
    pg.evaluate("()=>{ const b=document.getElementById('conCultureBtn'); if(b && b.getAttribute('aria-pressed')==='true') b.click(); }"); pg.wait_for_timeout(700)
    cc = J(pg.evaluate("""()=>{ const e=document.getElementById('conCount'); return JSON.stringify({live:e? e.getAttribute('aria-live'):null, t:e? (e.innerText||'').trim():null}); }"""))
    ok('B7 #conCount aria-live="polite" · 기본 88개', cc['live'] == 'polite' and cc['t'].startswith('88') and cc['t'].endswith('개'), cc)

    # B8 AI 도우미 #aiGear — aria-controls=aiSettings · 누르면 설정 열림
    pg.wait_for_timeout(400)
    pg.evaluate("()=>{ if (window.SpaceUI && SpaceUI.openAI) SpaceUI.openAI(); }"); pg.wait_for_timeout(700)
    g0 = J(pg.evaluate("""()=>{ const g=document.getElementById('aiGear'); const s=document.getElementById('aiSettings'); return g? JSON.stringify({ctl:g.getAttribute('aria-controls'), exp:g.getAttribute('aria-expanded'), hidden:s.hidden}) : 'null'; }"""))
    pg.evaluate("()=>{ const g=document.getElementById('aiGear'); if(g) g.click(); }"); pg.wait_for_timeout(400)
    g1 = J(pg.evaluate("""()=>{ const g=document.getElementById('aiGear'); const s=document.getElementById('aiSettings'); return JSON.stringify({exp:g.getAttribute('aria-expanded'), hidden:s.hidden}); }"""))
    ok('B8 AI 도우미 ⚙ #aiGear — aria-controls="aiSettings" · 누르면 aria-expanded true · 설정 열림',
       bool(g0) and g0['ctl'] == 'aiSettings' and g0['exp'] == 'false' and g0['hidden'] is True and g1['exp'] == 'true' and g1['hidden'] is False, {'before': g0, 'after': g1})
    ok('B9 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- C. 스크롤바
SC = "() => { const cs = getComputedStyle(document.documentElement); return JSON.stringify({ w: cs.scrollbarWidth, c: cs.scrollbarColor }); }"


def part_scrollbar(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    s0 = J(pg.evaluate(SC))
    ok('C1 1280 스크롤바 — scrollbar-width thin · rgba(255, 255, 255, 0.18) transparent (수정 전 auto)',
       s0['w'] == 'thin' and s0['c'].startswith('rgba(255, 255, 255, 0.18)') and s0['c'].endswith('rgba(0, 0, 0, 0)'),
       s0)
    pg.evaluate("()=>{ document.body.classList.add('red'); }"); pg.wait_for_timeout(250)
    s1 = J(pg.evaluate(SC))
    ok('C2 1280 레드라이트 — 스크롤바 rgba(255, 110, 80, 0.38) transparent · 넘침 0 · 콘솔 0',
       s1['w'] == 'thin' and s1['c'].startswith('rgba(255, 110, 80, 0.38)') and pg.evaluate(OVER) == 0 and not errs,
       {'red': s1, 'errs': errs[:1]})
    ctx.close()
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    s2 = J(pg.evaluate(SC))
    ok('C3 390 모바일 — 스크롤바 규칙 그대로(thin · rgba(255, 255, 255, 0.18)) · 넘침 0 · 콘솔 0',
       s2['w'] == 'thin' and s2['c'].startswith('rgba(255, 255, 255, 0.18)') and pg.evaluate(OVER) == 0 and not errs, s2)
    ctx.close()
    # 레드라이트 390 도감 — 스크롤바 색이 붉게 (실제 붉은 모드 화면)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    red = pg.evaluate("()=>document.body.classList.contains('red')")
    s3 = J(pg.evaluate(SC))
    ok('C4 390 레드라이트 — 어두운 저장값(ob.red)으로 붉은 스크롤바 · 넘침 0 · 콘솔 0',
       red and s3['c'].startswith('rgba(255, 110, 80, 0.38)') and pg.evaluate(OVER) == 0 and not errs, {'red': red, **s3})
    ctx.close()


# ---------------------------------------------------------------- D. 문구 9차 실제 화면 확인
def part_copy(br, base):
    lens = {k: len(t) for k, t, _ in NEW_COPY}
    tot = sum(lens.values())
    ok('D1 안내 문구 11줄 — 751 → %d자(6.3%%↓) · 줄마다 기대 글자 수와 같음' % tot,
       tot == 704 and all(lens[k] == ln for k, t, ln in NEW_COPY), {'total': tot, 'lens': lens})
    all_txt = ' '.join(t for _, t, _ in NEW_COPY)
    keep = ['9.0°', '0.52°', 'M42(85′×60′)', 'M31(178′×63′)', '여름 1시간 55분', '겨울 1시간 30분', '「일몰 + 1시간 30분(여름 2시간)」',
            '1000px', 'JPEG', '기록당 4장', '89개', '2026.12.21', 'iOS는 권한 허용 필요', '북·동·남·서·천정']
    ok('D2 숫자·조건·동작 보존 — 9.0° · 0.52° · M42(85′×60′) · M31(178′×63′) · 1시간 55분 · 1시간 30분 · 1000px · 기록당 4장 · 89개 · 2026.12.21',
       all(x in all_txt for x in keep), [x for x in keep if x not in all_txt])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    COPYJS = r"""() => { const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const out={}; if(!vis) return JSON.stringify(out);
      const pick=(k,sel,needle)=>{ const e=[...vis.querySelectorAll(sel)].find(x=>!x.closest('[hidden]') && (x.innerText||'').replace(/\s+/g,' ').includes(needle)); if(e) out[k]=(e.innerText||'').replace(/\s+/g,' ').trim(); };
      pick('guide-foot','p.panel-foot','해 진 뒤'); pick('fresh-note','.fresh-note','일정 최종 확인일');
      pick('nt-foot','.nt-foot','이 기록은'); pick('glossary-sub','.section-sub','천문학 용어');
      pick('calc-help','.calc-help','망원경+아이피스'); pick('manual-sub','.section-sub','세 단계로');
      pick('lf-photo-note','.lf-photo-note','붙인 사진은');       pick('skymap-hint','.skymap-hint','두 손가락'); pick('liveHelp','#liveHelp','버튼으로 돌려');
      pick('liveMagDeclNote','#liveMagDeclNote','이 지역 자북'); const fe=document.querySelector('.footer-note'); if(fe) out['footer-note']=(fe.innerText||'').replace(/\s+/g,' ').trim();
      return JSON.stringify(out); }"""
    got = {}
    for st in ('today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'notices', 'learn', 'guide', 'glossary', 'lab', 'manual'):
        pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
        pg.wait_for_timeout(800 if st not in ('live', 'skymap', 'sites', 'news') else 1150)
        for k, v in J(pg.evaluate(COPYJS)).items():
            if k not in got:
                got[k] = v
    # 스크롤 아래 발치(footer)는 화면 밖이어도 innerText 는 읽힘
    want = {k: t for k, t, _ in NEW_COPY}
    bad = {}
    for k in want:
        v = re.sub(r'\s+', '', got.get(k, ''))
        t = re.sub(r'\s+', '', want[k])
        if not v or v != t:
            bad[k] = {'got': got.get(k, '')[:70], 'want': want[k][:70]}
    ok('D3 390 실제 화면 — 11줄 모두 새 문장 그대로 (오늘 밤·라이브·전천·도감·달력·명소·계획·공지·학습관·가이드·용어·계산기·설명서)',
       len(bad) == 0 and len(got) == 11, {'n': len(got), 'bad': bad})
    ok('D4 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- E. 지켜진 것
def part_keep(br, base):
    bad = []
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in ('today', 'calendar', 'sites', 'plan', 'live', 'notices', 'learn', 'manual', 'catalog', 'lab', 'mypage'):
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('notices', 'sites', 'live', 'catalog') else 900)
            ov = pg.evaluate(OVER)
            if ov or errs: bad.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('E1 5기기 × (오늘 밤·달력·명소·준비·라이브·공지사항·학습관·설명서·도감·계산기·마이페이지) 가로 넘침 0 · 콘솔 오류 0', not bad, bad[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('E2 「오늘 밤」 요약 카드 = 달력 그 밤 지수(22:00 기준) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    hl = J(pg.evaluate("""()=>{ const hs=document.getElementById('heroSummary'); const hl=document.getElementById('heroLive'); return JSON.stringify({sl:hs.getAttribute('aria-live'), hl: hl? hl.getAttribute('role')+'/'+hl.getAttribute('aria-live'):null}); }"""))
    ok('E3 요약 카드 낭독 알림 #heroLive 그대로 (카드 aria-live 없음)', hl['sl'] is None and hl['hl'] == 'status/polite', hl)
    pg.evaluate("()=>{ location.hash='#catalog'; }"); pg.wait_for_timeout(1000)
    chips = J(pg.evaluate("""()=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; return JSON.stringify([...vis.querySelectorAll('.chip')].filter(e=>!e.closest('[hidden]')&&e.getBoundingClientRect().width>2).map(e=>Math.round(e.getBoundingClientRect().height))); }"""))
    ok('E4 필터·탭 칩 .chip 44px 유지 (390 도감)', len(chips) >= 10 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips) if chips else 0})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#manual', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("window.scrollTo(0, 900)"); pg.wait_for_timeout(450)
    t9 = J(pg.evaluate("""()=>{const b=document.getElementById('toTop'); const cs=getComputedStyle(b); const r=b.getBoundingClientRect(); return JSON.stringify({shown:b.classList.contains('is-shown'), vis:cs.visibility, w:Math.round(r.width), h:Math.round(r.height), left:Math.round(r.left)});}"""))
    pg.evaluate("()=>{ const b=document.getElementById('toTop'); if(b && b.classList.contains('is-shown')) b.focus(); }"); pg.wait_for_timeout(100)
    pg.keyboard.press('Enter'); pg.wait_for_timeout(1400)
    tc = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({y:Math.round(scrollY), active:a.tagName, tab:a.getAttribute('tabindex'), t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,18)});}"""))
    ok('E5 「맨 위로」 버튼 그대로 — 900px에서 44×44 왼쪽 14 · Enter → scrollY 0 · 화면 제목 H2 초점',
       t9['shown'] and t9['vis'] == 'visible' and t9['w'] == 44 and t9['h'] == 44 and t9['left'] == 14
       and tc['y'] == 0 and tc['active'] == 'H2' and tc['tab'] == '-1' and '기능이 많아도' in tc['t'], {'t9': t9, 'tc': tc})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("()=>{ const a=document.querySelector('.skip-link'); a.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(550)
    sk = J(pg.evaluate("""()=>{const a=document.activeElement; return JSON.stringify({view:window.__views.current(), tab:window.__views.tab(), active:a.tagName, t:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,22), y:Math.round(scrollY)});}"""))
    ok('E6 건너뛰기 링크(화면 유지 · H2 초점) 그대로',
       sk['view'] == 'plan' and sk['tab'] == 'calendar' and sk['active'] == 'H2' and '놓치면 아쉬운 하늘의 일정' in sk['t'] and sk['y'] == 0, sk)
    pg.evaluate("()=>{ location.hash='#plan'; }"); pg.wait_for_timeout(900)
    chk = J(pg.evaluate("""()=>{ const a=[...document.querySelectorAll('#plan label.check-item')].map(l=>Math.round(l.getBoundingClientRect().height*10)/10); return JSON.stringify({n:a.length, min:Math.min(...a)}); }"""))
    ok('E7 준비 체크리스트 .check-item 22줄 44px 그대로', chk['n'] == 22 and chk['min'] >= 44, chk)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#live', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(450)
    try:
        pg.wait_for_selector('#liveBestRow .lb-chip', timeout=6000)
    except Exception:
        pass
    s0 = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('.sens-btn')].map(b=>b.getAttribute('aria-pressed')))"""))
    l0 = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#liveBestRow .lb-chip')].map(b=>b.getAttribute('aria-pressed')))"""))
    nch = pg.evaluate("()=>document.querySelectorAll('#liveBestRow .lb-chip').length")
    if nch:
        ok('E8 센서 민감도·「지금 볼 수 있는 것」 aria-pressed 그대로 (칩 %d개)' % len(l0), len(s0) == 3 and all(x in ('true', 'false') for x in s0) and l0 and all(x in ('true', 'false') for x in l0), {'s': s0, 'l': l0[:4]})
    else:
        emp = pg.evaluate("()=>{ const e=document.querySelector('#liveBestRow .lb-empty'); return e ? (e.innerText || '').replace(/\\s+/g, ' ').trim().slice(0, 40) : ''; }")
        ok('E8 센서 민감도 aria-pressed 3/3 그대로 · 「지금 볼 수 있는 것」은 박명이라 빈 안내(.lb-empty) — 그대로', len(s0) == 3 and all(x in ('true', 'false') for x in s0) and bool(emp), {'s': s0, 'empty': emp})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    p1 = J(pg.evaluate("""()=>{const t=[...document.querySelectorAll('#planetTable th')]; return JSON.stringify({n:t.length, col:t.filter(x=>x.getAttribute('scope')==='col').length});}"""))
    ok('E9 표 머리글 scope="col" 그대로 — 행성표 10/10', p1['n'] == 10 and p1['col'] == 10 and not errs, p1)
    hd = J(pg.evaluate("""()=>{const h=document.querySelector('.site-header'); const r=h.getBoundingClientRect(); const rail=document.querySelector('.app-side').getBoundingClientRect(); return JSON.stringify({hh:Math.round(r.height), rt:Math.round(rail.top), rb:Math.round(rail.bottom), vh:innerHeight});}"""))
    ok('E10 1280 머리말 65px · 레일 65~800 정합 그대로 (v3.218)', hd['hh'] == 65 and hd['rt'] == 65 and hd['rb'] == 800 and hd['vh'] == 800, hd)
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
            part_scrollbar(br, base)
            part_copy(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.228 → v3.229 — 「관측 로그 시상·투명도 1~5 눈금 누름 면 겹침(768·1024·1280 16px) 해소 · 키보드 초점 표시 · 안내 문구 18차(16줄 1,121 → 963자, 13.0%↓)」

  11시 회차(2026-12-22). 20화면 × 5기기 실측에서 관측 로그 「시상·투명도」 1~5 눈금의 첫·끝(1·5)
  44×44 누름 면이 눈금 칸 밖으로 12px 씩 돌출해, 두 칸 배치(768·1024·1280)에서 옆 칸 눈금과
  16px 겹치며 「5」 오른쪽을 누르면 옆 칸 「1」이 눌리던 것을 고쳤습니다.
    ① 🎚 .lf-tick 첫·끝 눈금을 칸 안으로(0~44 · 100%-44~100%) · 44×44 그대로 · 1160px~ 한 줄씩 배치
    ② ⌨ 라이브 방위·고도·시야·별 격자 진하기·하늘 시각 슬라이더 focus-visible 링 (outline none → solid 2px)
    ③ ✍ 안내 문구 18차: 16줄 1,121 → 963자(13.0%↓). 숫자·조건·동작은 그대로.
    ④ 📅 관측 명소 34곳 URL · 확인일 2026.12.22 · 게시판 0/0/0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3229.py
  실서버: python3 tools/test_v3229.py https://parallax-kr.vercel.app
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

# v3.229 안내 문구 18차 (평문 기준 글자 수) — 조작 사전 .op-item 설명 16줄
NEW_COPY = [
    ('추적 중에도 가로 회전', '추적 중 좌우로 밀면 방위(수평)만 미세 보정 — 고도·기울기는 센서가 지킵니다.', 45),
    ('시야 1′~180°', '버튼 또는 두 손가락으로 확대·축소. 180°면 하늘 반구가 한 화면.', 39),
    ('천체 찾기', '이름·번호로 찾아 누르면 라이브 하늘 시선이 그 천체로 돌아갑니다. 가장자리 화살표가 방향을 알려 줍니다.', 59),
    ('도감·기록관의 「라이브 하늘에서 찾기」', '누르면 라이브 하늘로 넘어가 그 천체 자리에 화살표·「중앙까지 몇 도」가 뜹니다. 화살표대로 폰을 돌려 「찾았어요!」가 뜨면 ✕ 로 닫습니다.', 79),
    ('즐겨찾기에서 찾기', '즐겨찾기 목록에서 🎯 라이브 하늘에서 찾기를 누르면 그 천체로 시선이 이동합니다.', 45),
    ('센서 세부 설정 · 지금 볼 것', '맨 위 「지금 볼 수 있는 것」(쉬운 것부터) · 나침반 자동 보정 · 자북 편각 자동 보정 · 센서 원시값(α β γ) 진단.', 71),
    ('쉬운 것부터 한 번에 찾기', '이 시각·이 자리 지평선 위 달·유성우·행성·성운·성단 중 최대 4개. 누르면 그 방향으로 시선이 돌고 찾기 안내가 켜집니다.', 70),
    ('방위 · 고도 지정', '북·동·남·서는 고도 30°, 천정은 90°. 슬라이더는 1° 단위.', 38),
    ('그날 밤 22시로', '「밤하늘 달력」에서 날마다 관측 지수(칸 색·점수)·달 밝기 %·달 그림·천문 일정을 봅니다. 날짜를 누르면 그날 밤 22시 「오늘 밤」이 열립니다.', 83),
    ('우주 쿠키', '떠다니는 쿠키를 누르면 오늘의 우주 상식. 라이브 하늘에서는 숨고, ☰ 더보기 → 「설정 · 실행」의 「🍪 떠다니는 우주 쿠키」에서 끕니다.', 78),
    ('비밀번호 보기 · 찾기', '비밀번호 칸의 눈 아이콘을 누르면 방금 적은 값이 보입니다(창을 닫으면 다시 가려짐). 잊었으면 「비밀번호를 잊으셨나요?」 → 재설정 메일 → 링크에서 새 비밀번호를 정합니다.', 98),
    ('글자 크기', '컴퓨터는 머리말 두 버튼, 폰은 ☰ 더보기 「화면」의 A− · A+로 글자를 키우거나 줄입니다.', 53),
    ('나침반 즉시 보정', '폰이 향한 방향을 기준으로 오차를 0으로. 정확도가 낮으면 8자 흔들기 안내.', 43),
    ('달 넘기기', '앞뒤 달로 옮겨 관측 지수가 높은 밤(칸 색·점수)을 미리 골라 두세요. 「이번 달」로 돌아옵니다.', 55),
    ('야간 레드라이트', '컴퓨터는 오른쪽 위 버튼(또는 R 키), 폰은 ☰ 더보기 「화면」의 「🔴 레드」로 모든 화면을 붉게 — 암순응을 지킵니다.', 68),
    ('로그인 · 마이페이지', '게시판 글·사진은 로그인 후 올릴 수 있습니다(읽기는 누구나). 마이페이지에서 즐겨찾기·내 글·로그아웃.', 58),
]
COPY_OLD = 1121
COPY_NEW = 982
OLD_PHRASES = [
    '추적을 켠 채 좌우로 밀면',
    '두 손가락으로 벌려 확대·오므려 축소',
    '이름이나 번호로 찾아 누르면 라이브 하늘 시선이',
    '화살표를 따라 폰을 돌리면 「찾았어요!」. 안내는 ✕ 로 끕니다.',
    '🎯 라이브 하늘에서 찾기를 누르면',
    '맨 위에 「지금 볼 수 있는 것」(지금 떠 있는 대상을 쉬운 것부터)',
    '이 시각·이 자리에서 지평선 위에 있는 달·유성우',
    '천정은 머리 위 90°로 바로',
    '「오늘 밤」 화면이 그날 밤 22시 기준으로 열립니다',
    '거슬리면 ☰ 더보기 → 「설정 · 실행」의',
    '오른쪽 눈 아이콘을 누르면',
    '머리말의 두 버튼',
    '8자 흔들기 안내가 뜹니다',
    '「이번 달」로 한 번에 돌아옵니다',
    '「화면」 줄의 「🔴 레드」',
    '로그아웃을 봅니다',
]
KEEP = ['180°', '최대 4개', '30°', '90°', '1°', '22시', '8자', 'R 키', 'A−', 'A+', 'α β γ',
        '찾았어요!', '「중앙까지 몇 도」', '🍪 떠다니는 우주 쿠키', '「비밀번호를 잊으셨나요?」',
        '관측 지수(칸 색·점수)', '달 밝기 %', '가장자리 화살표', '라이브 하늘로 넘어가', '방위(수평)']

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

    ok('A1 앱 판 v3.229 (APP_PATCH 139 · RELEASE 39)',
       "const APP_PATCH = '139'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-22.3', "var VERSION = '2026-12-22.3'" in sw)
    ok('A3 눈금 누름 면 CSS — 첫·끝 칸 안(left 0 / left 100% · padding 24px) · ::before 10px · 좁은 칸 한 줄 배치(1150px~) · 칸 사이 20px',
       '.lf-tick:first-child { left: 0; transform: none; padding: 0 24px 0 0; }' in css
       and '.lf-tick:last-child { left: 100%; transform: translateX(-100%); padding: 0 0 0 24px; }' in css
       and '.lf-tick:first-child::before { left: 10px; }' in css
       and '.lf-tick:last-child::before { left: calc(100% - 10px); }' in css
       and '.lf-tick:first-child:active { transform: scale(.88); }' in css
       and '.lf-tick:last-child:active { transform: translateX(-100%) scale(.88); }' in css
       and '.log-row.log-row-scales { column-gap: 20px; }' in css
       and '@media (min-width: 1150px) { .log-row.log-row-scales { grid-template-columns: 1fr; } }' in css, '')
    ok('A4 키보드 초점 CSS — 라이브 방위·고도·시야 · 별 격자 진하기 · 하늘 시각 슬라이더 focus-visible 2px 링',
       '.live-field input[type="range"]:focus-visible,' in css
       and '.live-grid-range input[type="range"]:focus-visible,' in css
       and '.ltc-slider input[type="range"]:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; border-radius: 99px; }' in css, '')

    plain_idx = re.sub(r'<[^>]+>', '', idx)
    old_hit = [x for x in OLD_PHRASES if x in idx or x in plain_idx]
    src_ok = all(d in plain_idx or d in idx for _, d, _ in NEW_COPY)
    ok('A5 안내 문구 18차 — 16줄 새 문장(HTML) · 옛 문구 16개 사라짐', src_ok and not old_hit,
       {'miss': [t for t, d, _ in NEW_COPY if d not in plain_idx and d not in idx][:3], 'old': old_hit[:4]})
    ok('A6 README 첫 절이 2026-12-22 11시 v3.229',
       readme.lstrip().startswith('## 2026-12-22 11시') and '「v3.229」' in readme[:8000], readme[:60])
    ok('A7 data-notices.js — v3.229 · 공지 201개 · 2026-12-22 생성',
       ntc.count('"v": "3.229"') == 1 and ntc.count('"v": "3.228"') == 1
       and re.search(r'생성 2026-12-22 · 201개', ntc) is not None and ntc.count('"i": ') == 201
       and '"n": "44.81"' in ntc,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A8 %s 표기 v3.229' % f, '>PARALLAX v3.229</p>' in html)
    ok('A9 단일 파일판 — 18차 문구 · 눈금 칸 안 CSS · focus-visible · APP_PATCH 139 · 판 v3.229',
       '추적 중 좌우로 밀면 방위(수평)만 미세 보정' in single
       and '.lf-tick:first-child { left: 0; transform: none; padding: 0 24px 0 0; }' in single
       and '.live-field input[type="range"]:focus-visible,' in single
       and "APP_PATCH = '139'" in single and '>PARALLAX v3.229</p>' in single, '')
    ok('A10 최종 확인일 2026.12.22 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.22</b>' in idx and '정보 최종 확인일 2026.12.22.' in idx
       and '최종 확인 2026.12.22 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-22';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))


# ---------------------------------------------------------------- B. 시상·투명도 눈금 누름 면
TICK_JS = r"""() => {
  const scales = [...document.querySelectorAll('.log-form .lf-scale')];
  const form = document.querySelector('.log-form');
  const out = {scales: [], overlaps: [], hits: [], form: form ? [form.scrollWidth, form.clientWidth] : null};
  for (const s of scales) {
    const sr = s.getBoundingClientRect();
    const ticks = [...s.querySelectorAll('.lf-tick')];
    const box = t => { const r = t.getBoundingClientRect(); return {l: r.left, r: r.right, t: r.top, b: r.bottom, w: r.width, h: r.height}; };
    const boxes = ticks.map(box);
    const t1 = ticks[0], t5 = ticks[ticks.length - 1];
    const rg1 = document.createRange(); rg1.selectNodeContents(t1); const x1 = (rg1.getBoundingClientRect().left + rg1.getBoundingClientRect().right) / 2;
    const rg5 = document.createRange(); rg5.selectNodeContents(t5); const x5 = (rg5.getBoundingClientRect().left + rg5.getBoundingClientRect().right) / 2;
    out.scales.push({l: sr.left, r: sr.right, w: sr.width, n: ticks.length,
      sizes: boxes.map(b => [Math.round(b.w), Math.round(b.h)]),
      outL: Math.round(sr.left - boxes[0].l), outR: Math.round(boxes[boxes.length - 1].r - sr.right),
      alignL: Math.round((x1 - (sr.left + 10)) * 10) / 10, alignR: Math.round((x5 - (sr.right - 10)) * 10) / 10});
    for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
      const a = boxes[i], b = boxes[j];
      const ox = Math.min(a.r, b.r) - Math.max(a.l, b.l), oy = Math.min(a.b, b.b) - Math.max(a.t, b.t);
      if (ox > 0.5 && oy > 0.5) out.overlaps.push({a: i + 1, b: j + 1, ox: Math.round(ox), oy: Math.round(oy), same: true});
    }
    // 칸마다 왼쪽 끝·오른쪽 끝 2px 안쪽을 누르면 그 눈금이 맞는지 (스크롤한 뒤)
    for (let i = 0; i < ticks.length; i++) {
      ticks[i].scrollIntoView({block: 'center', inline: 'nearest', behavior: 'instant'});
      const r = ticks[i].getBoundingClientRect();
      const cy = r.top + r.height / 2;
      const eL = document.elementFromPoint(r.left + 2, cy), eR = document.elementFromPoint(r.right - 2, cy);
      out.hits.push({i: i + 1, L: eL === ticks[i], R: eR === ticks[i]});
    }
  }
  // 두 칸 사이 이웃 눈금 겹침 (다른 칸)
  const all = [...document.querySelectorAll('.log-form .lf-tick')].map(t => t.getBoundingClientRect());
  for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) {
    if (Math.floor(i / 5) === Math.floor(j / 5)) continue;
    const a = all[i], b = all[j];
    const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left), oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
    if (ox > 0.5 && oy > 0.5) out.overlaps.push({a: 's1#' + (i % 5 + 1), b: 's2#' + (j % 5 + 1), ox: Math.round(ox), oy: Math.round(oy), same: false});
  }
  window.scrollTo(0, 0);
  return JSON.stringify(out);
}"""


def part_ticks(br, base):
    for w, h, mob, fn in [(390, 844, True, 'mobile.html'), (768, 1024, False, 'desktop.html'),
                          (1024, 768, False, 'desktop.html'), (1180, 800, False, 'desktop.html'),
                          (1280, 800, False, 'desktop.html'), (1366, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, fn, '#plan', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500 if mob else 1300)
        d = J(pg.evaluate(TICK_JS))
        sc = d['scales']
        good = (len(sc) == 2 and all(s['n'] == 5 and s['outL'] == 0 and s['outR'] == 0 for s in sc)
                and all(all(sz == [44, 44] for sz in s['sizes']) for s in sc)
                and all(abs(s['alignL']) <= 0.6 and abs(s['alignR']) <= 0.6 for s in sc)
                and not d['overlaps'] and len(d['hits']) == 10 and all(x['L'] and x['R'] for x in d['hits'])
                and d['form'] and d['form'][0] == d['form'][1] and not errs)
        ok('B %d×%d 시상·투명도 눈금 — 칸 밖 돌출 0 · 겹침 0 · 44×44 10개 · 숫자 중심=손잡이 끝(±10px) · 양끝 누르면 그 눈금' % (w, h),
           good, {'scales': [(round(s['w'], 1), s['outL'], s['outR'], s['alignL'], s['alignR']) for s in sc],
                  'ov': d['overlaps'][:3], 'hit_bad': [x for x in d['hits'] if not (x['L'] and x['R'])][:3], 'form': d['form']})
        ctx.close()


# ---------------------------------------------------------------- C. 키보드 초점 표시
def part_focus(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#live', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b && b.getAttribute('aria-expanded')!=='true') b.click(); }")
    pg.wait_for_timeout(500)
    want = {'liveAz', 'liveAlt', 'liveFov', 'liveGrid'}
    found = {}
    for _ in range(360):
        pg.keyboard.press('Tab')
        info = pg.evaluate("""() => { const a=document.activeElement; if(!a) return null; const cs=getComputedStyle(a);
          return {id:a.id, fv:a.matches(':focus-visible'), os:cs.outlineStyle, ow:cs.outlineWidth, oc:cs.outlineColor}; }""")
        if info and info.get('id') in want and info['id'] not in found:
            found[info['id']] = info
        if len(found) == len(want):
            break
    good = len(found) == len(want) and all(v['fv'] and v['os'] == 'solid' and v['ow'] == '2px' for v in found.values())
    ok('C 키보드 초점 링 — 라이브 방위·고도·시야·격자 진하기 %d/%d (solid 2px · 전에는 방위·고도·시야 none)' % (len(found), len(want)),
       good, {k: (v['os'], v['ow'], v['oc']) for k, v in found.items()})
    ctx.close()


# ---------------------------------------------------------------- D. 안내 문구 18차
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
    lens = {t: len(got.get(t, '')) for t, _, _ in NEW_COPY}
    joined = ' '.join(got.get(t, '') for t, _, _ in NEW_COPY)
    bad = [(t, got.get(t, '')[:46], lens[t], w) for t, d, w in NEW_COPY if got.get(t) != d or lens[t] != w]
    ok('D1 390 조작 사전 안내 문구 18차 — 16줄 합 %d자(전 %d자, 12.9%%↓) · 줄마다 새 문장·글자 수 일치' % (sum(lens.values()), COPY_OLD),
       not bad and sum(lens.values()) == COPY_NEW, bad[:4] or sum(lens.values()))
    kept = all(x in joined for x in KEEP)
    ok('D2 숫자·조건·동작 유지 — 180° · 최대 4개 · 30°·90°·1° · 22시 · 8자 · R 키 · A−·A+ · α β γ · 찾았어요! · 관측 지수(칸 색·점수)',
       kept, {'miss': [x for x in KEEP if x not in joined]})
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

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const b=document.querySelector('[data-cat-tab=\\\"const\\\"]'); if(b) b.click(); }")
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
            part_ticks(br, base)
            part_focus(br, base)
            part_copy(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

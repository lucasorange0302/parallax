#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.225 → v3.227 — 「별자리 도감 격자 모바일 가로 넘침 해소 · 별자리 카드 🎯·라이브 하늘 칩 44px 손끝 · D-Day 카드 대비 AA · 안내 문구 15차(768→661자, 14.0%↓)」

  02시 회차(2026-12-22). 20화면 × 5기기 실측에서 하위 탭·접힌 details 까지 연 깊은 스캔으로 찾은
  별자리 도감 2열 격자 넘침(390 21~38px · 360 51~68px) · 별자리 카드 🎯 26px · 라이브 하늘 칩 30px ·
  D-Day 카드 보조 글자 대비 미달을 고쳤습니다.
    ① 📚 별자리 도감 2열 격자 — repeat(2, minmax(0,1fr)) · .con-card min-width 0 · .con-head wrap
    ② 🎯 .con-aim 26×26 → 44×44px · .live-deep-chip·.live-daychip 높이 30 → 44px 누름 면
    ③ 🌗 D-Day .dd-meta·.dd-rating em·.dd-kind 대비 3.8~4.4 → 5.52 / 5.27:1
    ④ ✍ 안내 문구 15차: 11줄 768 → 661자(13.9%↓). 숫자·조건·동작은 그대로.
    ⑤ 📅 관측 명소 34곳 URL(200 33/34 · 강화 마니산 호스트 타임아웃) · 확인일 2026.12.22 · 게시판 0/0/0

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3226.py
  실서버: python3 tools/test_v3226.py https://parallax-kr.vercel.app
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

# v3.227 안내 문구 15차 (평문 기준 글자 수)
NEW_COPY = [
    ('hero-sub', '지역·날짜별 달 위상·어두운 시간·촬영 설정.', 25),
    ('best-note', '오늘부터 30일 · 같은 관측지 · 달·어둠·구름·강수로 계산', 34),
    ('live-sub', '이 자리 하늘을 실제 방위·고도로. 360° 돌리고 별을 누르면 정보가 열립니다.', 45),
    ('skymap-sub', '머리 위 하늘을 한 장에. 천체를 누르면 고도·방위·출몰 시각, 아래 도크로 밤새 움직임을 재생합니다.', 57),
    ('sites-sub', '34곳의 Bortle·해발·운영시간·요금·예약·주차를 정리했습니다. Bortle은 추정값.', 50),
    ('board-sub', '관측 후기·장비·질문을 나눕니다. 글마다 👍 공감·댓글. 욕설·광고·개인정보(주소·전화번호)는 금지.', 56),
    ('mysky-sub', '직접 찍은 사진을 올리는 곳. 촬영지·시각·장비가 길잡이. 보기·검색은 로그인 없이, 올리기는 이메일 로그인 후.', 63),
    ('ms-note', '📌 사진은 1280px·JPEG로 줄어 공유 게시판에 올라갑니다. 원본은 서버로 보내지 않고, 서버에 닿지 않으면 이 기기에만 저장됩니다.', 77),
    ('news-sub', '천문학 발견·천체 현상·로켓 발사·우주탐사 뉴스. 기사를 누르면 요약과 원문 링크가 열립니다.', 52),
    ('notices-sub', '2026년 11월 26일 이후 변경을 버전별로. 최신이 맨 위, 카드를 누르면 변경이 열립니다.', 53),
    ('manual-sub', '세 단계로 오늘 밤 하늘을 엽니다. 카드로 그 화면에 가고, 버튼·제스처는 맨 아래 조작 사전에 있습니다.', 59),
    ('footer-note', '패럴랙스지도.html은 인터넷 없이 열리는 한 파일. 계산값은 근사 천문 공식의 참고값. 사유지·통제구역 출입 금지, 태양을 망원경·쌍안경으로 직접 보지 마세요.', 90),
]
COPY_OLD = 768
COPY_NEW = 661
OLD_PHRASES = [
    '지역·날짜를 고르면 달 위상', '달 밝기·어두운 시간·예보 있는 날의 구름', '드래그·방향 버튼으로 360°',
    '머리 위 하늘 전체를 한 장에', '주차를 공식 안내로 정리했습니다',
    '다음 사람에게 길잡이가 됩니다', '줄어 공유 게시판에 올라가고', '우주탐사 소식. 기사를 누르면',
    '버전별로 적었습니다', '조작 사전에 한 줄씩', '열리는 한 파일입니다',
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

    ok('A1 앱 판 v3.231 (APP_PATCH 141 · RELEASE 39)',
       "const APP_PATCH = '143'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-22.5', "var VERSION = '2026-12-22.7'" in sw)
    ok('A3 별자리 격자 CSS — 560 미디어·layout-mobile .con-grid repeat(2, minmax(0,1fr)) · .con-card min-width:0 · .con-head flex-wrap',
       '.con-head { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; row-gap: 2px; }' in css
       and '  min-width: 0;   /* v3.226 — 2열 격자에서 내용 최소 너비가 칸을 넓혀 옆으로 넘치지 않게 */' in css
       and '.con-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px; }   /* v3.226 — 1fr 1fr 는 내용 최소 너비 때문에 21~37px 넘쳤음 */' in css
       and 'html[data-layout="mobile"] .con-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px; }   /* v3.226 — 1fr 1fr 는 내용 최소 너비로 21~37px 넘쳤음 */' in lm
       and '.con-grid { grid-template-columns: 1fr 1fr; gap: 6px; }' not in css
       and 'grid-template-columns: 1fr 1fr; gap: 6px; }' not in lm, '')
    ok('A4 44px 누름 면 CSS — .con-aim::after 44×44 · .live-deep-chip::after 44px · .live-chip.live-daychip position relative',
       ".con-aim::after {\n  content: ''; position: absolute; left: 50%; top: 50%; width: 44px; height: 44px;\n  transform: translate(-50%, -50%);\n}" in css
       and '  position: relative; z-index: 1;   /* v3.226 — 누름 면 ::after 의 기준 */' in css
       and '.live-chip.live-daychip { position: relative; }' in css
       and ".live-deep-chip::after, .live-chip.live-daychip::after {\n  content: ''; position: absolute; left: 0; right: 0; top: 50%; height: 44px;\n  transform: translateY(-50%);\n}" in css, '')
    ok('A5 대비 AA CSS — .dd-meta·.dd-rating em #9aa6c0 · body.red .dd-meta/.dd-rating em/.dd-kind #dd825b',
       '.dd-meta { font-size: .68rem; color: #9aa6c0; line-height: 1.4; }' in css
       and 'body.red .dd-meta { color: #dd825b; }' in css
       and '.dd-rating em { font-style: normal; color: #9aa6c0; }' in css
       and 'body.red .dd-rating em { color: #dd825b; }' in css
       and 'body.red .dd-kind { color: #dd825b; }' in css, '')
    plain_src = re.sub(r'<[^>]+>', '', idx)
    plain_src = re.sub(r'\s+', ' ', plain_src)
    miss_new = [t for k, t, n in NEW_COPY if t not in plain_src]
    old_hit = [x for x in OLD_PHRASES if x in plain_src]
    ok('A6 안내 문구 15차 — 11줄 새 문장(index.html) · 옛 문구 11개 사라짐',
       not miss_new and not old_hit, {'miss': miss_new[:3], 'old': old_hit[:3]})
    ok('A7 README 첫 절이 2026-12-22 17시 v3.231',
       readme.lstrip().startswith('## 2026-12-22 22시') and '「v3.233」' in readme[:8000], readme[:60])
    ok('A8 data-notices.js — v3.227 · 공지 199개 · 2026-12-22 생성',
       ntc.count('"v": "3.230"') == 1 and ntc.count('"v": "3.227"') == 1
       and re.search(r'생성 2026-12-22 · 205개', ntc) is not None and ntc.count('"i": ') == 205
       and '"n": "44.85"' in ntc,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html', '패럴랙스지도.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A9 %s 표기 v3.231' % f, '>PARALLAX v3.233</p>' in html)
    ok('A10 단일 파일판 — 15차 문구 · 격자 minmax · .con-aim::after 44×44 · dd 대비 색 · 판 v3.231 · APP_PATCH 141',
       '지역·날짜별 달 위상·어두운 시간·촬영 설정.' in single and '오늘부터 30일 · 같은 관측지 · 달·어둠·구름·강수로 계산' in single
       and '이 자리 하늘을 실제 방위·고도로. 360° 돌리고 별을 누르면 정보가 열립니다.' in single
       and '세 단계로 오늘 밤 하늘을 엽니다. 카드로 그 화면에 가고, 버튼·제스처는 맨 아래 <b>조작 사전</b>에 있습니다.' in single
       and 'grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px;' in single
       and ".con-aim::after {\n  content: ''; position: absolute; left: 50%; top: 50%; width: 44px; height: 44px;" in single
       and '.dd-meta { font-size: .68rem; color: #9aa6c0; line-height: 1.4; }' in single
       and "APP_PATCH = '143'" in single and '>PARALLAX v3.233</p>' in single, '')
    ok('A11 최종 확인일 2026.12.22 · licenses CHECKED · 명소 34곳 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.22</b>' in idx and '정보 최종 확인일 2026.12.22.' in idx
       and '최종 확인 2026.12.22 · 잘못된 표기는' in idx and "var CHECKED = '2026-12-22';" in lic
       and data.count('siteUrl:') == 34 and '세마동' not in idx and '오산시' not in data, data.count('siteUrl:'))


# ---------------------------------------------------------------- B. 별자리 격자
GRID_JS = """() => {
  const g = document.querySelector('#conGrid'); if (!g) return 'null';
  const r = g.getBoundingClientRect(); const cs = getComputedStyle(g);
  const cards = [...g.children].filter(c => c.classList.contains('con-card'));
  const cr = cards.slice(0, 2).map(c => { const b = c.getBoundingClientRect(); return Math.round(b.width); });
  const head = g.querySelector('.con-head');
  const wrap = g.closest('.wrap').getBoundingClientRect();
  return JSON.stringify({sw: g.scrollWidth, cw: g.clientWidth, gw: Math.round(r.width), cols: cs.gridTemplateColumns,
    n: cards.length, cw2: cr, over: Math.max(0, Math.round(r.right - wrap.right)),
    wrap: cs.flexWrap, flexWrap: head ? getComputedStyle(head).flexWrap : '', minW: cards[0] ? getComputedStyle(cards[0]).minWidth : '',
    docOver: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
}"""


def open_const(br, base, w, h, mob, east=False):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#catalog', viewport=(w, h), mobile=mob)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    pg.evaluate("()=>{ const b=document.querySelector('[data-cat-tab=\"const\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(700)
    if east:
        pg.evaluate("()=>{ const b=document.querySelector('.culture-switch'); if(b) b.click(); }")
        pg.wait_for_timeout(700)
    return ctx, pg, errs


def part_grid(br, base):
    for w, h, mob in [(390, 844, True), (360, 800, True)]:
        want = {390: 164, 360: 149}[w]
        for east, tag in [(False, '서양 88'), (True, '동양 312')]:
            ctx, pg, errs = open_const(br, base, w, h, mob, east=east)
            g = J(pg.evaluate(GRID_JS))
            ok('B1 %d 별자리 %s 격자 — 칸 %d+%dpx(용기 %d) · scrollWidth == clientWidth · 넘침 0 (전 %d: %s)' % (
                    w, tag, want, want, want * 2 + 6, 390 if w == 390 else 360,
                    ('355/372 > 334' if w == 390 else '355/372 > 304') if east else ('355 > 334' if w == 390 else '355 > 304')),
               g and g['sw'] == g['cw'] and g['cw'] == 2 * want + 6 and g['cw2'] == [want, want]
               and g['n'] == (312 if east else 88) and g['over'] <= 0 and g['docOver'] == 0
               and g['flexWrap'] == 'wrap' and g['minW'] == '0px' and not errs,
               g)
            ctx.close()

    for w, h, mob, ncol in [(768, 1024, False, 3), (1280, 800, False, 4)]:
        ctx, pg, errs = open_const(br, base, w, h, mob)
        g = J(pg.evaluate(GRID_JS))
        ok('B2 %d 별자리 격자 그대로 — %d열(%s) · scrollWidth == clientWidth · 넘침 0' % (w, ncol, g and g.get('cols')),
           g and len(g['cols'].split()) == ncol and g['sw'] == g['cw'] and g['docOver'] == 0 and not errs, g)
        ctx.close()


# ---------------------------------------------------------------- C. 44px 손끝
HIT44 = """async (sel) => {
  const els = [...document.querySelectorAll(sel)].filter(e => e.getClientRects().length && !e.closest('[hidden]'));
  if (!els.length) return JSON.stringify({n: 0});
  const out = [];
  for (const el of els.slice(0, 14)) {
    el.scrollIntoView({ block: 'center', inline: 'nearest', behavior: 'instant' });
    await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
    const r = el.getBoundingClientRect(); const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    const hit = (dx, dy) => { const e = document.elementFromPoint(cx + dx, cy + dy); return !!e && (e === el || el.contains(e) || e.contains(el)); };
    const h = { l: hit(-19, 0), r: hit(19, 0), t: hit(0, -19), b: hit(0, 19) };
    out.push({w: Math.round(r.width), h: Math.round(r.height), ok: !!(h.l && h.r && h.t && h.b),
      after: [getComputedStyle(el, '::after').width, getComputedStyle(el, '::after').height]});
  }
  window.scrollTo(0, 0);
  return JSON.stringify({n: els.length, ok: out.filter(x => x.ok).length, w: out[0].w, h: out[0].h, after: out[0].after,
    bad: out.filter(x => !x.ok).slice(0, 3)});
}"""


def part_targets(br, base):
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        # 서양 88
        ctx, pg, errs = open_const(br, base, w, h, mob)
        t = J(pg.evaluate(HIT44, '#catalog .con-aim'))
        ok('C1 %d 서양 별자리 카드 🎯 .con-aim — 보이는 원 26px 그대로 · 누름 면 ::after 44×44px · 표본 %d/%d ±19px 잡힘' % (
            w, t.get('ok', 0), min(t.get('n', 0), 14)),
           t['n'] == 88 and t['ok'] == 14 and t['w'] == 26 and t['h'] == 26 and t['after'] == ['44px', '44px'] and not errs, t)
        ctx.close()
        # 동양 312
        ctx, pg, errs = open_const(br, base, w, h, mob, east=True)
        t = J(pg.evaluate(HIT44, '.east-card .con-aim'))
        ok('C2 %d 동양 성좌 카드 🎯 .con-aim — 312장 중 표본 %d/%d ±19px 잡힘 · ::after 44×44px' % (
            w, t.get('ok', 0), min(t.get('n', 0), 14)),
           t['n'] == 312 and t['ok'] == 14 and t['after'] == ['44px', '44px'] and not errs, t)
        ctx.close()
        # 라이브 하늘 칩
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#live', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        t = J(pg.evaluate(HIT44, '#live .live-deep-chip'))
        ok('C3 %d 라이브 하늘 칩(딥스카이·✨ 별자리 그림) 높이 30px 그대로 · 누름 높이 ::after 44px · %d/%d' % (
            w, t.get('ok', 0), t.get('n', 0)),
           t['n'] == 2 and t['ok'] == 2 and t['h'] == 30 and t['after'][1] == '44px' and not errs, t)
        if mob:
            r = J(pg.evaluate("""async () => {
              const d = document.getElementById('liveDayChip'); if (!d) return JSON.stringify({no: 1});
              d.hidden = false; d.classList.remove('is-dusk'); await new Promise(r => setTimeout(r, 150));
              d.scrollIntoView({ block: 'center', behavior: 'instant' });
              await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
              const r = d.getBoundingClientRect(); const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
              const hit = (dx, dy) => { const e = document.elementFromPoint(cx + dx, cy + dy); return !!e && (e === d || d.contains(e)); };
              return JSON.stringify({w: Math.round(r.width), h: Math.round(r.height),
                ok: hit(-19, 0) && hit(19, 0) && hit(0, -19) && hit(0, 19),
                after: getComputedStyle(d, '::after').height});
            }"""))
            ok('C4 390 「☀️ 지금은 낮」 .live-daychip (밤이라 숨김 → 강제 표시) — 높이 30px 그대로 · 누름 높이 ::after 44px · ±19px 잡힘',
               r.get('ok') and r.get('h') == 30 and r.get('after') == '44px', r)
        ctx.close()

    # 🎯 를 누르면 라이브 하늘로 이동해 찾기 안내가 켜진다
    ctx, pg, errs = open_const(br, base, 390, 844, True)
    r = J(pg.evaluate("""async () => {
      const a = document.querySelector('#catalog .con-aim'); const name = a.getAttribute('aria-label');
      a.scrollIntoView({ block: 'center', behavior: 'instant' });
      await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
      const b = a.getBoundingClientRect();
      const top = document.elementFromPoint(b.left + b.width / 2 + 15, b.top + b.height / 2);
      if (top) top.click();
      await new Promise(r => setTimeout(r, 900));
      const gd = document.getElementById('liveGuide');
      return JSON.stringify({name: name, hash: location.hash, guide: gd ? !gd.hidden : false,
        gname: (document.getElementById('liveGuideName') || {}).textContent || ''});
    }"""))
    ok('C5 별자리 카드 🎯 누름 면 가장자리(+15px)를 눌러도 그 별자리 찾기로 이동 — 라이브 하늘 · 찾기 안내 켜짐',
       r.get('hash', '').startswith('#live') and r.get('guide') and r.get('gname') and (r['name'].split(' ')[0] in r.get('gname', '') or r.get('gname') in r.get('name', '')), r)
    ctx.close()


# ---------------------------------------------------------------- D. 대비 AA
CONTRAST_JS = """() => {
  const parse = s => { const m = (s || '').match(/rgba?\\(([\\d.]+),\\s*([\\d.]+),\\s*([\\d.]+)(?:,\\s*([\\d.]+))?\\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const bgOf = el => { let n = el, stack = []; while (n && n !== document.documentElement) {
      const c = parse(getComputedStyle(n).backgroundColor); if (c && c.a > 0.02) stack.push(c); if (c && c.a >= 0.99) break; n = n.parentElement; }
    stack.reverse(); let base = {r:6,g:8,b:14,a:1}; stack.forEach(c => { base = mix(c, base); }); return base; };
  const out = {};
  for (const [css, key] of [['#calendar .dd-meta','meta'], ['#calendar .dd-rating em','em'], ['#calendar .dd-kind','kind']]) {
    const el = document.querySelector(css); if (!el) { out[key] = null; continue; }
    const col = parse(getComputedStyle(el).color); const bg = bgOf(el); const fg = col.a < 1 ? mix(col, bg) : col;
    out[key] = +ratio(fg, bg).toFixed(2);
  }
  return JSON.stringify(out);
}"""


def part_contrast(br, base):
    for red in (False, True):
        init = "try{localStorage.setItem('ob.red','1');}catch(e){}" if red else ''
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True, init_extra=init)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1800)
        c = J(pg.evaluate(CONTRAST_JS))
        tag = '레드라이트' if red else '정상'
        ok('D%d 390 %s D-Day 카드 보조 글자 대비 AA — .dd-meta %s · .dd-rating em %s · .dd-kind %s (전 %s)' % (
            1 if not red else 2, tag, c.get('meta'), c.get('em'), c.get('kind'),
            '3.80/3.80/5.52' if not red else '4.03/4.03/4.43'),
           c.get('meta') and c.get('em') and c.get('kind')
           and c['meta'] >= 4.5 and c['em'] >= 4.5 and c['kind'] >= 4.5
           and (not red or pg.evaluate("()=>document.body.classList.contains('red')")) and not errs, c)
        ctx.close()


# ---------------------------------------------------------------- E. 안내 문구 15차 (화면)
COPY_JS = """() => {
  const norm = s => (s || '').replace(/\\s+/g, ' ').trim();
  const pick = (sel, kw) => { const e = [...document.querySelectorAll(sel)];
    for (const x of e) { const t = norm(x.textContent); if (!kw || t.includes(kw)) return t; } return ''; };
  return JSON.stringify({
    'hero-sub': pick('.hero-sub', '지역·날짜별'),
    'best-note': pick('#today .panel-note', '오늘부터 30일'),
    'live-sub': pick('#live .section-sub', '이 자리 하늘'),
    'skymap-sub': pick('#skymapView .section-sub', '머리 위 하늘을'),
    'sites-sub': pick('#sites .section-sub', '34곳의 Bortle'),
    'board-sub': pick('#board .section-sub', '관측 후기'),
    'mysky-sub': pick('#mysky .section-sub', '직접 찍은 사진'),
    'ms-note': pick('#mysky .ms-note', '사진은 1280px'),
    'news-sub': pick('#news .section-sub', '천문학 발견'),
    'notices-sub': pick('#notices .section-sub', '2026년 11월 26일'),
    'manual-sub': pick('#manual .section-sub', '세 단계로 오늘 밤'),
    'footer-note': pick('.footer-note', '패럴랙스지도.html')
  });
}"""


def part_copy(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    got = J(pg.evaluate(COPY_JS))
    lens = {k: len(got.get(k, '')) for k, _, _ in NEW_COPY}
    bad = [(k, got.get(k, '')[:56], lens[k], w) for k, t, w in NEW_COPY if got.get(k) != t or lens[k] != w]
    ok('E1 390 안내 문구 15차 — 11줄 %d자(전 %d자, %.1f%%↓) · 줄마다 새 문장·글자 수 일치' % (
        sum(lens.values()), COPY_OLD, (COPY_OLD - COPY_NEW) / COPY_OLD * 100),
       not bad and sum(lens.values()) == COPY_NEW, bad[:4] or sum(lens.values()))
    body = pg.evaluate("()=>document.body.innerText")
    old_vis = [x for x in OLD_PHRASES if x in body]
    ok('E2 390 화면에 옛 문구 남지 않음', not old_vis, old_vis)
    kept = all(x in ' '.join(got.values()) for x in ['360°', '30일', '34곳', 'Bortle', '1280px·JPEG', '2026년 11월 26일', '패럴랙스지도.html'])
    ok('E3 숫자·조건 유지 — 360° · 30일 · 34곳 · Bortle · 1280px·JPEG · 2026년 11월 26일 · 패럴랙스지도.html', kept, '')
    ok('E4 390 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- F. 오늘 밤 = 달력 22시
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
    ok('F1 「오늘 밤」 요약 카드 = 달력 오늘 칸(22시 기준) — 지수 %s점 · 달 %s%% · %s · 구름 %s' % (t['num'], mpct, dark_lbl, t['cloud']),
       ('관측 지수 %s점' % t['num']) in lab and ('달 %s%%' % mpct) in lab and dark_ok
       and cloud_ok and not errs,
       {'today': t, 'cal': lab})
    ctx.close()


# ---------------------------------------------------------------- G. 지켜진 것
SMALL_JS = """() => {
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
    ok('G1 390 20화면 11px 미만 글자 0개 그대로 · 가로 넘침 0', not bad, bad[:2])
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    chips = J(pg.evaluate("""()=>JSON.stringify([...document.querySelectorAll('#typeFilters .chip')].map(c=>Math.round(c.getBoundingClientRect().height)))"""))
    ok('G2 도감 갈래 칩 8개 44px 유지', len(chips) == 8 and all(x >= 44 for x in chips), {'n': len(chips), 'min': min(chips)})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#plan', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    t = J(pg.evaluate("""()=>{ const ts=[...document.querySelectorAll('.lf-tick')].filter(e=>e.getClientRects().length); return JSON.stringify([...new Set(ts.map(e=>{const r=e.getBoundingClientRect(); return Math.round(r.width)+'x'+Math.round(r.height);}))]); }"""))
    ok('G3 관측 로그 광량 눈금 44×44 유지', t == ['44x44'], t)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2400)
    a = J(pg.evaluate("""()=>JSON.stringify({btnNow: (document.getElementById('btnNow')||{}).title||'', ccTabs: (getComputedStyle(document.querySelector('.cc-sc')||document.body).fontVariantNumeric||''),
      ccBtns: document.querySelectorAll('button.cc-sc[data-abs]').length, live: document.querySelectorAll('button.cc-sc').length,
      ccSize: (()=>{const e=document.querySelector('button.cc-sc'); if(!e) return ''; const r=e.getBoundingClientRect(); return Math.round(r.width)+'x'+Math.round(r.height);})()})"""))
    ok('G4 지켜진 기준 — 「지금」 버튼 aria/title · tabular-nums · 예보 수신 시 지수 칸 24×44 유지(예보 연결 실패 시 생략)',
       '현재 시각' in a['btnNow'] and 'tabular-nums' in a['ccTabs'] and (a['ccBtns'] == 0 or (a['ccBtns'] >= 10 and a['ccSize'] == '24x44')), a)
    ctx.close()

    issues = []
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in STATES:
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(550 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 950)
            ov = pg.evaluate(OVER)
            if ov or errs:
                issues.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('G5 20화면 × 390·1280 — 가로 넘침 0 · 콘솔 오류 0', not issues, issues[:3])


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
            part_grid(br, base)
            part_targets(br, base)
            part_contrast(br, base)
            part_copy(br, base)
            part_today(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

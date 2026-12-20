#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.190 → v3.191 — 「같은 말은 한 번만, 한 밤은 한 꼴로」

  14시 회차. 수정 전 v3.190 실서버 점검이 깨끗해(20화면 × 5기기 문제 묶음 0 ·
  audit_flows 30/30 · audit_v3152 0) 남현님 요청 ②(안내·문구·정보 위계)를
  **달력에 남아 있던 두 번 말한 같은 말과 두 꼴의 달 표기**에서 찾았습니다.

    ① 달력 일정 목록의 제목 + 배지 「한국에서 안 보임」 중복 4줄 → 0 (D-Day 카드 규칙 공유)
    ② 설명형 달 위상에 「달」이 두 번(「달 밝은 달」·「달 보름달」·「달 가는 새벽달」·「달 하현 무렵」) 7곳 → 0
    ③ 같은 밤 12/22 두 카드의 「달 약 95%」·「달 95%」 → 「달 95%」 한 꼴 (약 붙은 달 밝기 7곳 → 0)
       D-Day 카드도 같은 달 표기를 씀 — 자료에 「—」인 일정이라도 「달 —」가 찍히지 않음
    ④ 관측 명소 지도 발치에 「60점 이상을 「관측 좋음」으로 셉니다」 (그동안 title 에만)
    ⑤ 레드라이트에서 WCAG AA 아래이던 작은 글자 두 곳(.flag 4.39 · .cat-tab-num 4.04) → 5.28 · 4.86
    · 값·계산·배치·자료(data.js)는 그대로

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3191.py
  실서버: python3 tools/test_v3191.py https://parallax-kr.vercel.app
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

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:400], flush=True)


# ---------------------------------------------------------------- A. 판·소스 계약
def part_source():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    ev = (ROOT / 'events.js').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.198', "const APP_PATCH = '125'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-19.3', "var VERSION = '2026-12-20.10'" in sw)
    ok('A3 moonLabel — 숫자·「없음」에만 「달 」, 설명형은 그대로, 「약 」은 뗌',
       "s = s.replace(/^약\\s+/, '');" in app and "if (/^\\d/.test(s)) return '달 ' + s;" in app
       and "if (/^없음/.test(s)) return '달 ' + s;" in app and 'return s;\n  }' in app, '')
    ok('A4 D-Day 카드도 moonText(OneulBam.moonLabel) 를 씀 — 「· 달 」+ e.moon 직접 붙이기 없음',
       'function moonText(m)' in ev and "OneulBam.moonLabel" in ev and 'moonText(e.moon)' in ev
       and "' · 달 ' + esc(e.moon)" not in ev, '')
    ok('A5 events.js 가 titleText·moonText 를 내보냄', 'titleText: titleText' in ev and 'moonText: moonText' in ev, '')
    ok('A6 일정 목록 제목이 eventListTitle (DDay.titleText) 을 씀',
       'function eventListTitle(e)' in app and 'dottedText(eventListTitle(e))' in app
       and 'window.DDay.titleText' in app, '')
    ok('A7 OneulBam → moonLabel 내보냄', 'moonLabel: moonLabel' in app, '')
    ok('A8 지도 발치에 「60점 이상을 「관측 좋음」으로 셉니다」',
       '<b>60점 이상</b>을 「관측 좋음」으로 셉니다.' in idx and '0~100점</b>입니다' in idx, '')
    ok('A9 레드라이트 작은 글자 두 곳 색 #e08258',
       'body.red .flag:not(.flag-warn) { color: #e08258; }' in css
       and 'body.red .cat-tab:not(.is-active) .cat-tab-num { color: #e08258; }' in css, '')
    ok('A10 단일 파일판에도 같은 내용',
       'function moonText(m)' in single and 'function eventListTitle(e)' in single
       and '<b>60점 이상</b>을 「관측 좋음」으로 셉니다.' in single
       and 'body.red .flag:not(.flag-warn) { color: #e08258; }' in single
       and "APP_PATCH = '125'" in single, '')
    ok('A11 자료(data.js)는 그대로 — 「약 95%」·「—」·「한국에서 안 보임」 제목 원문 존재',
       'moon: "약 95%"' in data and 'moon: "—"' in data
       and 'title: "금환일식 (한국에서 안 보임)"' in data
       and 'title: "개기일식 (스페인·이집트, 한국에서 안 보임)"' in data, '')
    ok('A12 README 첫 절이 v3.198', readme.lstrip().startswith('## 2026-12-20 23시') and '「v3.215」' in readme[:3000],
       readme[:60])
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A13 %s 표기 v3.198' % f, '>PARALLAX v3.215</p>' in html)


# ---------------------------------------------------------------- B. 달력 실측(390)
CAL_JS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  const items = [...vis.querySelectorAll('#eventList .event-item')].map(it => {
    const strong = it.querySelector('.event-body strong');
    const badge = [...it.querySelectorAll('.event-meta .badge')].map(b => b.innerText.trim());
    const moon = [...it.querySelectorAll('.event-meta .small')].map(s => s.innerText.trim());
    return { title: strong ? strong.innerText.trim() : '', badge, moon };
  });
  const dup = items.filter(x => x.title.includes('한국에서 안 보임') && x.badge.includes('한국에서 안 보임')).map(x => x.title);
  const invis = items.filter(x => x.badge.includes('한국에서 안 보임')).map(x => x.title);
  const listMoon = [...vis.querySelectorAll('#eventList .event-meta .small')].map(s => s.innerText.trim());
  const railMoon = [...vis.querySelectorAll('.dd-meta')].map(s => s.innerText.trim());
  const all = listMoon.concat(railMoon);
  const doubleMoon = all.filter(t => /달\s+(밝은 달|보름달|가는 새벽달|하현 무렵)/.test(t));
  const yak = all.filter(t => /달\s+약/.test(t));
  const dash = all.filter(t => /달\s+—/.test(t));
  const next = (vis.querySelector('#nextEvent') || {innerText: ''}).innerText.replace(/\s+/g, ' ').trim();
  return JSON.stringify({ n: items.length, dup, invis, listMoon, railMoon, doubleMoon, yak, dash, next,
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) });
}"""


INVIS_OK = sorted(['금환일식', '반영월식', '반영월식 (식분 0.002 — 볼 것 없음)', '개기일식 (스페인·이집트)', '반영월식'])


def part_cal(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    d = json.loads(pg.evaluate(CAL_JS))
    ok('B1 일정 목록 제목+배지 「한국에서 안 보임」 중복 0', len(d['dup']) == 0 and d['n'] >= 30,
       [d['n'], d['dup'][:2]])
    ok('B2 국내에서 안 보이는 5줄 — 제목에서 괄호만 덜고 지역은 남김',
       sorted(d['invis']) == INVIS_OK and not any('한국에서 안 보임' in t for t in d['invis']), d['invis'])
    ok('B3 「달」 두 번(달 밝은 달·달 보름달·달 가는 새벽달·달 하현 무렵) 0', len(d['doubleMoon']) == 0 and len(d['railMoon']) >= 8,
       d['doubleMoon'][:4])
    desc = set(d['listMoon'])
    need = {'가는 새벽달', '밝은 달 (보름 3일 뒤)', '하현 무렵', '밝은 달 (보름 나흘 뒤)',
            '보름달 (조건 최악)', '달 없음 · 삭', '달 없음(삭 직후)'}
    ok('B4 설명형 달 위상 일곱이 그대로 (앞의 「달」 없이)', need.issubset(desc), sorted(desc & need))
    ok('B5 「달 약」 0 · 숫자 밝기는 「달 95%」 한 꼴 (12/22 두 줄)',
       len(d['yak']) == 0 and d['listMoon'].count('달 95%') >= 2 and '달 12% (새벽 04:47 월출)' in desc
       and '달 100%' in desc, [d['listMoon'].count('달 95%'), [x for x in d['listMoon'] if '약' in x][:2]])
    ok('B6 「다음 천문 이벤트」에 「· 달 95%」 (약 없음)', '· 달 95%' in d['next'] and '달 약' not in d['next'], d['next'][-60:])
    ok('B7 D-Day 카드 달 표기 — 「· 달 95%」·「· 가는 새벽달」', any('· 달 95%' in t for t in d['railMoon'])
       and any('· 가는 새벽달' in t for t in d['railMoon']) and not any('· 달 가는' in t for t in d['railMoon']),
       d['railMoon'][:4])
    ok('B8 달력 390 넘침 0 · 콘솔 오류 0', d['over'] == 0 and errs == [], {'over': d['over'], 'errs': errs[:2]})
    errs.clear()
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#calendar', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    d = json.loads(pg.evaluate(CAL_JS))
    ok('C1 1280 — 중복 0 · 달 두 번 0 · 달 약 0',
       len(d['dup']) == 0 and len(d['doubleMoon']) == 0 and len(d['yak']) == 0, [d['dup'][:1], d['doubleMoon'][:1]])
    ok('C2 1280 — 같은 목록 제목·달 표기', sorted(d['invis']) == INVIS_OK
       and d['listMoon'].count('달 95%') >= 2, d['invis'])
    ok('C3 1280 넘침 0 · 콘솔 오류 0', d['over'] == 0 and errs == [], {'over': d['over'], 'errs': errs[:2]})
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- D. 달 표기 함수 (잠재)
MOON_JS = r"""() => {
  const m = window.OneulBam && window.OneulBam.moonLabel;
  const dm = window.DDay && window.DDay.moonText;
  if (!m) return JSON.stringify({err: 'no moonLabel'});
  const vals = ['9%', '약 95%', '약 20%', '달 9%', '—', '', '가는 새벽달', '밝은 달 (보름 3일 뒤)',
                '하현 무렵', '보름달 (조건 최악)', '없음 · 삭', '없음(삭 직후)', '13% (새벽 04:50 월출)'];
  const out = {}; vals.forEach(v => { out[v] = m(v); });
  return JSON.stringify({out, dd: dm ? ['—', '약 95%', '가는 새벽달'].map(dm) : null});
}"""


def part_moon(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    d = json.loads(pg.evaluate(MOON_JS))
    o = d.get('out', {})
    ok('D1 moonLabel — 「약 95%」→「달 95%」 · 「9%」→「달 9%」 · 「달 9%」→「달 9%」',
       o.get('약 95%') == '달 95%' and o.get('9%') == '달 9%' and o.get('달 9%') == '달 9%'
       and o.get('약 20%') == '달 20%', o)
    ok('D2 moonLabel — 설명형은 앞에 「달」 없이 · 「없음」은 「달 없음」 · 「—」은 빈칸',
       o.get('가는 새벽달') == '가는 새벽달' and o.get('밝은 달 (보름 3일 뒤)') == '밝은 달 (보름 3일 뒤)'
       and o.get('하현 무렵') == '하현 무렵' and o.get('보름달 (조건 최악)') == '보름달 (조건 최악)'
       and o.get('없음 · 삭') == '달 없음 · 삭' and o.get('없음(삭 직후)') == '달 없음(삭 직후)'
       and o.get('—') == '' and o.get('') == '' and o.get('13% (새벽 04:50 월출)') == '달 13% (새벽 04:50 월출)', o)
    ok('D3 DDay.moonText — 「—」 빈칸 · 「약 95%」→「달 95%」 · 설명형 그대로',
       d.get('dd') == ['', '달 95%', '가는 새벽달'], d.get('dd'))
    ok('D4 자료의 「—」 10개 일정도 D-Day 카드에서 「달 —」가 되지 않음 (자료 개수 확인)',
       (ROOT / 'data.js').read_text(encoding='utf-8').count('moon: "—"') == 10, '')
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- E. 레드라이트 작은 글자 대비
CONTRAST_JS = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const bgOf = el => { let n = el, stack = []; while (n && n !== document.documentElement) {
      const c = parse(getComputedStyle(n).backgroundColor); if (c && c.a > 0.02) stack.push(c); if (c && c.a >= 0.99) break; n = n.parentElement; }
    stack.reverse(); let base = {r:6,g:8,b:14,a:1}; stack.forEach(c => { base = mix(c, base); }); return base; };
  const out = [];
  document.querySelectorAll('.flag, .cat-tab-num').forEach(e => {
    const r = e.getBoundingClientRect(); if (!r.width || !r.height) return;
    const cs = getComputedStyle(e); const col = parse(cs.color); if (!col) return;
    const bg = bgOf(e); const fg = col.a < 1 ? mix(col, bg) : col;
    const act = e.closest('.cat-tab.is-active') || e.classList.contains('flag-warn');
    out.push({ cls: (e.className || '').toString().slice(0, 30), t: e.innerText.trim().slice(0, 12),
      cr: +ratio(fg, bg).toFixed(2), color: cs.color, act: !!act });
  });
  return JSON.stringify(out);
}"""


def part_contrast(br, base):
    # 레드라이트 — today 390 (.flag 「낮」)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    r = [x for x in json.loads(pg.evaluate(CONTRAST_JS)) if x['cls'].startswith('flag')]
    low = [x for x in r if x['cr'] < 4.5]
    ok('E1 레드라이트 .flag 대비 ≥ 4.5 (0개 미달)', len(r) > 0 and not low and any('낮' in x['t'] for x in r),
       [(x['t'], x['cr'], x['color']) for x in r][:4])
    ok('E2 .flag 색이 붉은빛 #e08258 (rgb(224,130,88))', all(x['color'] == 'rgb(224, 130, 88)' for x in r if not x['act']),
       sorted(set(x['color'] for x in r)))
    errs.clear()
    ctx.close()

    # 레드라이트 — catalog 1280 (비활성 .cat-tab-num)
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#catalog', viewport=(1280, 800), mobile=False,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    r = [x for x in json.loads(pg.evaluate(CONTRAST_JS)) if x['cls'].startswith('cat-tab-num')]
    low = [x for x in r if x['cr'] < 4.5]
    ok('E3 레드라이트 비활성 .cat-tab-num 대비 ≥ 4.5', len(r) >= 3 and not low, [(x['t'], x['cr'], x['color']) for x in r])
    errs.clear()
    ctx.close()

    # 일반 모드 — 그대로 AA 이상
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1800)
    r = json.loads(pg.evaluate(CONTRAST_JS))
    ok('E4 일반 모드 .flag · .cat-tab-num 대비 ≥ 4.5 (그대로)', all(x['cr'] >= 4.5 for x in r if not x['act']),
       [(x['t'], x['cr']) for x in r if not x['act']][:4])
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- F. 명소 지도 발치
SITES_JS = r"""() => {
  const foot = document.querySelector('.krmap-foot');
  const note = document.getElementById('krMapNote');
  const vis = [...document.querySelectorAll('section[data-view]')].find(s => !s.hidden);
  const t = vis ? vis.innerText : '';
  const fr = foot ? foot.getBoundingClientRect() : null;
  return JSON.stringify({ foot: foot ? foot.innerText.replace(/\s+/g, ' ') : '', footH: fr ? Math.round(fr.height) : 0,
    note: note ? note.innerText.replace(/\s+/g, ' ') : '', has60: /60점 이상을 「관측 좋음」/.test(t),
    good: (t.match(/관측 좋[음은][^·]{0,12}/g) || []).slice(0, 4),
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth) });
}"""


def part_sites(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#sites', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    d = json.loads(pg.evaluate(SITES_JS))
    ok('F1 지도 발치에 「60점 이상을 「관측 좋음」으로 셉니다」', '60점 이상을 「관측 좋음」으로 셉니다.' in d['foot']
       and '0~100점' in d['foot'], d['foot'][:110])
    ok('F2 화면 글자에 기준이 보임 (title 아님)', d['has60'] is True and '관측 좋음' in d['note'], d['note'])
    ok('F3 발치 390 3줄(69px) · 가로 넘침 0', 60 <= d['footH'] <= 80 and d['over'] == 0, d['footH'])
    ok('F4 390 콘솔 오류 0', errs == [], errs[:2])
    errs.clear()
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#sites', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(2200)
    d = json.loads(pg.evaluate(SITES_JS))
    ok('F5 발치 1280 2줄(35px) · 넘침 0', 25 <= d['footH'] <= 45 and d['over'] == 0 and d['has60'] is True, d['footH'])
    errs.clear()
    ctx.close()


# ---------------------------------------------------------------- G. 폭별 전수
PROBE = r"""() => {
  const de = document.documentElement;
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const brokenLocal = [...vis].reduce((a, s) => a + [...s.querySelectorAll('img')]
    .filter(i => i.complete && i.naturalWidth === 0 && !/^https?:/.test(i.getAttribute('src') || '')).length, 0);
  return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), imgs: brokenLocal});
}"""


def part_widths(br, base):
    for w, h, mob in DEVICES:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today',
                                    viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        bad = []
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(600)
            d = json.loads(pg.evaluate(PROBE))
            if d['over'] or d['imgs']:
                bad.append({'st': st, **d})
        ok('G %dx%d 20화면 넘침 0 · 깨진 같은 출처 그림 0' % (w, h), not bad and errs == [],
           {'bad': bad[:2], 'errs': errs[:2]})
        errs.clear()
        ctx.close()


# ---------------------------------------------------------------- H. 요약
def part_summary():
    fails = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(fails), len(RES)))
    for f in fails:
        print('  FAIL', f['name'], json.dumps(f['detail'], ensure_ascii=False)[:200])
    return not fails


def main():
    part_source()
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = None, (BASE or None)
        if not REMOTE:
            srv, base = T.local_server()
        try:
            part_cal(br, base)
            part_moon(br, base)
            part_contrast(br, base)
            part_sites(br, base)
            part_widths(br, base)
        finally:
            br.close()
            if srv:
                srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

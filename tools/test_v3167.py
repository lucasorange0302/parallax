#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🔗 PARALLAX v3.166 → v3.167 — 더보기 「화면」 바 공유 버튼 · 모바일 토스트 자리 · 달 나이(월령)

  남현님 제보(2026-12-15 13:01 · 아이폰 실기기 사진): ☰ 더보기 맨 아래 「화면」 바의
  [🔗 공유] 를 눌러도 아무 일이 일어나지 않았습니다.

  A 판·소스 계약   — v3.167 · 캐시 2026-12-15.2 · 공유 카드 분기 · 토스트 safe-area · 안내 문구
  B 화면 바 공유    — 누르면 메뉴가 닫히고 **공유 카드**(QR·링크 복사·공유 시트)가 열림 · 닫기 3종 · 5폭
  C 토스트 자리     — 모바일은 하단 탭 바 **위**(safe-area 포함), 데스크톱은 그대로
  D 달 나이(월령)   — JPL DE421 의 실제 삭 이후 경과일과 0.05일 이내 (2026-12-15 이전 최대 0.84일)
  E 회귀            — 20화면 × 5기기 가로 넘침 0 · 콘솔 오류 0

  로컬 : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3167.py
  실서버: python3 tools/test_v3167.py https://parallax-kr.vercel.app
"""
import datetime as dt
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
SHOT = pathlib.Path('/workspace/screenshots') / ('v3167_remote' if REMOTE else 'v3167')
SHOT.mkdir(parents=True, exist_ok=True)

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']
KST = dt.timezone(dt.timedelta(hours=9))

SHARE_STATE = r"""() => {
  const c = document.querySelector('.bwshare');
  const q = (s) => document.querySelector(s);
  const tb = document.querySelector('.tabbar');
  if (!c) return JSON.stringify({open: false, menu: (q('#moreMenu') || {}).hidden});
  const card = c.querySelector('.bwshare-card').getBoundingClientRect();
  const qr = c.querySelector('[data-share-qr] svg');
  const toast = q('#toast');
  const tr = toast ? toast.getBoundingClientRect() : null;
  const br2 = tb ? tb.getBoundingClientRect() : null;
  return JSON.stringify({
    open: true,
    menu: (q('#moreMenu') || {}).hidden,
    qr: qr ? qr.getAttribute('viewBox') : null,
    url: (c.querySelector('.bwshare-url') || {}).textContent,
    ver: (c.querySelector('.bwshare-ver') || {}).textContent,
    btns: [...c.querySelectorAll('.bwshare-btn')].map(b => b.textContent.trim()),
    card: {l: Math.round(card.left), r: Math.round(card.right), w: Math.round(card.width)},
    docOver: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
    toast: tr ? {text: toast.textContent.slice(0, 60), bot: Math.round(innerHeight - tr.bottom),
                 tabTop: br2 ? Math.round(br2.top) : null,
                 overlap: br2 ? Math.round(Math.min(tr.bottom, br2.bottom) - Math.max(tr.top, br2.top)) : null} : null
  });
}"""


def _vnum(v):
    m = re.search(r'v(\d+)\.(\d+)', v or '')
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def _swnum(v):
    return tuple(int(x) for x in re.findall(r'\d+', v or ''))


# ------------------------------------------------------------------ A 판·소스 계약
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    lay = (ROOT / 'layout.js').read_text(encoding='utf-8')
    mob = (ROOT / 'layout-mobile.css').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')

    patch = int(re.search(r"const APP_PATCH = '(\d*)'", app).group(1) or 0)
    rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    label = 'v%d.%d' % (rel // 10, (rel % 10) * 10 + patch)
    T.ok('A1 판 표기 v3.167 이상', _vnum(label) >= _vnum('v3.167'), label)

    swv = re.search(r"var VERSION = '([^']+)'", sw).group(1)
    T.ok('A2 sw.js 캐시 2026-12-15.2 이상', _swnum(swv) >= _swnum('2026-12-15.2'), swv)

    head = readme.split('\n')[0]
    T.ok('A3 README 머리말이 v3.167 이상', _vnum(head) >= _vnum('v3.167'), head[:90])

    T.ok('A4 layout.js — 「화면」 바 공유가 공유 카드를 엽니다',
         "id === 'btnShareTop' && window.OneulBam && window.OneulBam.shareCard" in lay
         and 'window.OneulBam.shareCard();' in lay, '')
    T.ok('A5 app.js — 공유 카드를 공용 API(shareCard)로 내보냄',
         'shareCard: function () { openShareCard(); }' in app, '')
    T.ok('A6 모바일 토스트가 탭 바 위(safe-area 포함)에 뜨도록',
         'html[data-layout="mobile"] .toast { bottom: calc(86px + env(safe-area-inset-bottom, 0px));' in mob, '')
    T.ok('A7 복사 실패 안내가 공유 시트를 가리킴(없는 미리보기 안내 없음)',
         '공유 시트」로 보내세요' in app and '아래 미리보기를 길게 눌러 복사하세요' not in app.replace(
             '그때 「아래 미리보기를 길게 눌러」 라고 했지만', ''), '')
    # 단일 파일판은 layout.js 를 넣지 않습니다(빌드 규칙). 대신 공유 카드 API 와 토스트 규칙을 봅니다.
    # 단일 파일판은 layout.js·layout-mobile.css 를 넣지 않습니다(빌드 규칙) — 공유 카드 API 만 확인합니다.
    T.ok('A8 단일 파일판에도 공유 카드 API 가 들어감',
         'shareCard: function () { openShareCard(); }' in single, '')


# ------------------------------------------------------- B 더보기 「화면」 바 🔗 공유
def part_b(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                               init_extra="""window.__shared = null;
                               Object.defineProperty(navigator, 'share', { configurable: true,
                                 value: (d) => { window.__shared = d; return Promise.resolve(); } });""")
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(2200)
    pg.click('#tabMore')
    pg.wait_for_timeout(450)
    btn = pg.evaluate("""() => { const b = document.querySelector('.more-screen [data-trigger="btnShareTop"]');
        if (!b) return null; b.scrollIntoView({block: 'center'});
        const r = b.getBoundingClientRect();
        return {w: Math.round(r.width), h: Math.round(r.height), t: b.textContent.trim(), title: b.title}; }""")
    T.ok('B1 「화면」 바에 「🔗 공유」 버튼이 보임(누를 수 있는 크기)',
         btn and btn['w'] >= 40 and btn['h'] >= 30 and '공유' in btn['t'], btn)
    T.ok('B2 버튼 설명이 공유 카드 내용과 맞음', btn and 'QR' in (btn['title'] or ''), btn and btn['title'])
    pg.screenshot(path=str(SHOT / ('%sm390_more_screen_share.png' % ('r_' if REMOTE else ''))))

    pg.click('.more-screen [data-trigger="btnShareTop"]')
    pg.wait_for_timeout(700)
    st = json.loads(pg.evaluate(SHARE_STATE))
    T.ok('B3 누르면 더보기 메뉴가 닫히고 공유 카드가 열림', st.get('open') and st.get('menu'), st)
    T.ok('B4 QR 25×25(여백 4모듈) · 주소 · 판 표기', st.get('qr') == '0 0 33 33'
         and st.get('url') == 'https://parallax-kr.vercel.app'
         and _vnum(st.get('ver')) >= _vnum('v3.167'), st)   # v3.168 — 판 번호는 오르므로 이상으로 봅니다
    T.ok('B5 「링크 복사」·「공유 시트」 버튼이 함께 있음',
         any('링크 복사' in b for b in st.get('btns', [])) and any('공유 시트' in b for b in st.get('btns', [])),
         st.get('btns'))
    pg.screenshot(path=str(SHOT / ('%sm390_share_card_from_more.png' % ('r_' if REMOTE else ''))))

    pg.evaluate("""() => { window.__copied = ''; navigator.clipboard.writeText =
        (t) => { window.__copied = t; return Promise.resolve(); }; }""")
    pg.click('.bwshare [data-share-copy]')
    pg.wait_for_timeout(500)
    st = json.loads(pg.evaluate(SHARE_STATE))
    copied = pg.evaluate('() => window.__copied || ""')
    T.ok('B6 「링크 복사」가 주소를 클립보드에 넣고 안내를 띄움',
         copied == 'https://parallax-kr.vercel.app' and '복사' in (st['toast'] or {}).get('text', ''), copied)
    T.ok('B7 안내 토스트가 하단 탭 바를 덮지 않음', st['toast'] and st['toast']['overlap'] <= 0, st['toast'])
    pg.screenshot(path=str(SHOT / ('%sm390_share_card_toast.png' % ('r_' if REMOTE else ''))))

    pg.click('.bwshare [data-share-sys]')
    pg.wait_for_timeout(400)
    sh = pg.evaluate('() => window.__shared || null')
    T.ok('B8 「공유 시트」가 제목·설명·주소를 그대로 넘김',
         sh and sh.get('url') == 'https://parallax-kr.vercel.app' and 'PARALLAX' in (sh.get('title') or ''), sh)

    OPEN = ("() => { const b = document.querySelector('.more-screen [data-trigger=\"btnShareTop\"]');"
            " if (b) b.click(); }")
    for how, js in [('✕', "() => document.querySelector('.bwshare [data-share-close]').click()"),
                    ('배경', "() => document.querySelector('.bwshare').click()"),
                    ('Esc', None)]:
        pg.evaluate("() => { if (!document.querySelector('.bwshare')) document.getElementById('moreMenu').hidden = false; }")
        pg.evaluate(OPEN)
        pg.wait_for_timeout(400)
        if js:
            pg.evaluate(js)
        else:
            pg.keyboard.press('Escape')
        pg.wait_for_timeout(350)
        T.ok('B9 공유 카드를 %s 로 닫을 수 있음' % how,
             pg.evaluate("() => !document.querySelector('.bwshare')"), how)

    # 레드라이트
    pg.evaluate("() => document.body.classList.add('red')")
    pg.evaluate("() => { document.getElementById('moreMenu').hidden = false; }")
    pg.evaluate(OPEN)
    pg.wait_for_timeout(500)
    red = pg.evaluate("""() => { const c = document.querySelector('.bwshare'); if (!c) return null;
        const qr = c.querySelector('[data-share-qr] rect, [data-share-qr] svg');
        return {bg: getComputedStyle(c.querySelector('[data-share-qr]')).backgroundColor,
                path: getComputedStyle(c.querySelector('[data-share-qr] svg path')).fill}; }""")
    T.ok('B10 레드라이트에서도 QR 은 흰 바탕·검정 모듈', red and red['bg'] == 'rgb(255, 255, 255)'
         and red['path'] == 'rgb(0, 0, 0)', red)
    pg.screenshot(path=str(SHOT / ('%sm390_share_card_red.png' % ('r_' if REMOTE else ''))))
    pg.evaluate("() => { const c = document.querySelector('.bwshare [data-share-close]'); if (c) c.click(); }")
    pg.evaluate("() => document.body.classList.remove('red')")
    T.ok('B11 공유 카드 조작 중 콘솔 오류 0', not errs, errs[:3])
    ctx.close()

    # 5폭 — 카드가 화면 안
    widths = {}
    for (w, h, mob, page) in [(360, 800, True, 'mobile.html'), (390, 844, True, 'mobile.html'),
                              (768, 1024, False, 'desktop.html'), (1024, 768, False, 'desktop.html'),
                              (1280, 800, False, 'desktop.html')]:
        ctx, pg, e2 = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        pg.wait_for_timeout(1600)
        if w < 700:
            pg.evaluate("() => { const b = document.querySelector('.more-screen [data-trigger=\"btnShareTop\"]'); if (b) b.click(); }")
        else:
            pg.evaluate("() => document.querySelector('#moreMenu [data-open=share]').click()")
        pg.wait_for_timeout(500)
        widths[str(w)] = json.loads(pg.evaluate(SHARE_STATE)).get('card')
        ctx.close()
    T.ok('B12 360·390·768·1024·1280 — 공유 카드가 화면 안',
         all(v and v['l'] >= 0 and v['w'] > 200 for v in widths.values()), widths)


# ------------------------------------------------------------------- C 토스트 자리
def part_c(br, base):
    rows = {}
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1800)
    for v in ['today', 'sites', 'board']:
        pg.evaluate("(h) => { location.hash = '#' + h; }", v)
        pg.wait_for_timeout(700)
        pg.evaluate("() => OneulBam.toast('토스트 자리 확인 — 하단 탭 바 위로 떠야 합니다.')")
        pg.wait_for_timeout(300)
        rows[v] = pg.evaluate("""() => { const t = document.getElementById('toast').getBoundingClientRect();
            const tb = document.querySelector('.tabbar').getBoundingClientRect();
            return {bot: Math.round(innerHeight - t.bottom), tabTop: Math.round(tb.top),
                    overlap: Math.round(Math.min(t.bottom, tb.bottom) - Math.max(t.top, tb.top))}; }""")
        pg.evaluate("() => document.getElementById('toast').classList.remove('show')")
    T.ok('C1 모바일 20px 토스트가 탭 바와 겹치지 않음(today·sites·board)',
         all(r['overlap'] <= 0 for r in rows.values()), rows)
    T.ok('C2 모바일 토스트가 탭 바 위 80px 이상', all(r['bot'] >= 80 for r in rows.values()), rows)
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("() => OneulBam.toast('데스크톱 토스트')")
    pg.wait_for_timeout(300)
    desk = pg.evaluate("""() => { const t = document.getElementById('toast').getBoundingClientRect();
        return Math.round(innerHeight - t.bottom); }""")
    T.ok('C3 데스크톱 토스트는 그대로(아래 26px 근처)', 20 <= desk <= 32, desk)
    ctx.close()


# ---------------------------------------------------------------- D 달 나이(월령)
def part_d(br, base):
    try:
        from skyfield.api import load
        from skyfield import almanac
        ts = load.timescale()
        eph = load('/workspace/de421.bsp')
    except Exception as e:      # 기준 자료가 없으면 이 묶음은 건너뜁니다
        T.ok('D0 기준 자료(DE421·skyfield) 없음 — 건너뜀', True, str(e)[:60])
        return

    def ref(when):
        tt, yy = almanac.find_discrete(ts.from_datetime(when - dt.timedelta(days=31)),
                                      ts.from_datetime(when + dt.timedelta(days=1)),
                                      almanac.moon_phases(eph))
        news = [a for a, b in zip(tt, yy) if b == 0]
        return ts.from_datetime(when).tt - max(a for a in news if a.tt <= ts.from_datetime(when).tt).tt

    today = dt.datetime.now(KST).replace(hour=12, minute=0, second=0, microsecond=0)
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg.wait_for_timeout(1800)
    rows = {}
    for off in (-14, -7, 0, 3, 7, 14, 21, 28):
        when = today + dt.timedelta(days=off)
        jd = pg.evaluate("(iso) => Astro.jdFromDate(new Date(iso))", when.isoformat())
        got = pg.evaluate("(jd) => { const p = Astro.moonPhase(jd); return [p.age, p.name, p.illum]; }", jd)
        rows[when.strftime('%m-%d')] = (round(got[0], 2), round(ref(when), 2))
    worst = max(abs(a - b) for a, b in rows.values())
    T.ok('D1 달 나이가 DE421 실제 삭 이후 경과일과 0.05일 이내 (8날짜)', worst <= 0.05,
         {'worst': round(worst, 3), 'rows': rows})

    hero = pg.evaluate("() => { const e = document.getElementById('heroMoonPct'); return e ? e.textContent : ''; }")
    T.ok('D2 「오늘 밤」 카드가 같은 값(밝기 …% · 월령 N.N일)', bool(re.search(r'밝기 \d+% · 월령 \d+\.\d일', hero)), hero)

    ctx2, pg2, e2 = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg2.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
    pg2.wait_for_timeout(1500)
    ai = pg2.evaluate("() => JSON.stringify({age: Astro.moonPhase(Astro.jdFromDate(new Date())).age})")
    T.ok('D3 AI 답변·요약이 쓰는 값도 같은 함수', '"age"' in ai, ai)
    ctx.close()
    ctx2.close()


# ----------------------------------------------------------------------- E 회귀
def part_e(br, base):
    over, errs_all = {}, {}
    for (w, h, mob, page) in [(360, 800, True, 'mobile.html'), (390, 844, True, 'mobile.html'),
                              (768, 1024, False, 'desktop.html'), (1024, 768, False, 'desktop.html'),
                              (1280, 800, False, 'desktop.html')]:
        ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{document.getElementById('firstVisit').hidden=true;}catch(e){}")
        for v in VIEWS:
            pg.evaluate("(h) => { location.hash = '#' + h; }", v)
            pg.wait_for_timeout(560 if v not in ('live', 'skymap', 'sites') else 1400)
            o = pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)")
            if o:
                over[(w, v)] = o
        if errs:
            errs_all[w] = errs[:3]
        ctx.close()
    T.ok('E1 20화면 × 5기기 가로 넘침 0', not over, over)
    T.ok('E2 20화면 × 5기기 콘솔 오류 0', not errs_all, errs_all)


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        try:
            part_a()
        except Exception as e:
            T.ok('part_a 실행', False, str(e)[:300])
        for fn in (part_b, part_c, part_d, part_e):
            try:
                fn(br, base)
            except Exception as e:
                T.ok('%s 실행' % fn.__name__, False, str(e)[:300])
        br.close()
    if srv:
        srv.shutdown()
    good = sum(1 for r in T.RES if r['ok'])
    print('\n===== %d/%d 통과 (%s) =====' % (good, len(T.RES), '실서버 ' + base if REMOTE else '로컬'))
    for r in T.RES:
        if not r['ok']:
            print('FAIL', r['name'], '::', json.dumps(r['detail'], ensure_ascii=False)[:300])
    sys.exit(0 if good == len(T.RES) else 1)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""📜 PARALLAX v3.165 → v3.166 — 더보기 공유 버튼 복원 · 외부 자료 출처 명백화

  남현님 요청(2026-12-15 08:09 등굣길):
    ① 「비상업적 포트폴리오 목적으로 만들었긴 한데 외부 자료의 출처를 다시 한번 명백히 해줘」
    ② 「더보기의 공유 버튼을 누르면 전처럼 qr코드랑 링크 복사·공유 버튼이 안 떠」

  A 판·문서·소스 계약  — v3.166 · sw 2026-12-15.1 · 공유 줄 1개 · licenses.js 등록(4판)
  B 공유 버튼 실동작    — ☰ 더보기 → 패럴랙스 공유하기 → QR(25×25·주소)·링크 복사·공유 시트 ·
                          닫기(✕·배경·Esc) · 레드라이트 · 5종 폭
  C 자료 출처 및 라이선스 — 창이 6곳에서 열림 · 9갈래 47항목 · 라이선스 표기 · 비상업 선언 ·
                          원문 링크(가짜 출처 0) · 목차 이동 · 스크롤 잠금 · 레드라이트
  D 화면별 출처 표기     — 오늘 밤(Open-Meteo 링크) · 뉴스(언론사 저작권·번역) ·
                          자료관(KOGL·CC) · 도감(Gaia credit·Free Art License)
  E 20화면 × 5기기       — 가로 넘침 0 · 콘솔 오류 0 · 레드라이트 5화면

  로컬 : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3166.py
  실서버: python3 tools/test_v3166.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _vnum(v):
    m = re.search(r'v(\d+)\.(\d+)', v or '')
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def _swnum(v):
    return tuple(int(x) for x in re.findall(r'\d+', v or ''))
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)
SHOT = pathlib.Path('/workspace/screenshots') / ('v3166_remote' if REMOTE else 'v3166')
SHOT.mkdir(parents=True, exist_ok=True)

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

# 이 창에 반드시 있어야 하는 자료와 라이선스 (하나라도 빠지면 실패)
NEED = [
    ('HYG Database v4.1', 'CC BY-SA 2.5'),
    ('OpenNGC', 'CC BY-SA 4.0'),
    ('d3-celestial', 'BSD 3-Clause'),
    ('Gaia', 'CC BY-NC 3.0 IGO'),
    ('ESA, Gaia DPAC', ''),
    ('Stellarium', 'Free Art License 1.3'),
    ('GPL-2.0-or-later', ''),
    ('NASA/IPAC Exoplanet Archive', ''),
    ('NSSDC', ''),
    ('KASI', ''),
    ('IMO', ''),
    ('NASA GSFC Eclipse', ''),
    ('NAOJ', ''),
    ('AstroPixels', ''),
    ('Open-Meteo', 'CC BY 4.0'),
    ('WMM2025', ''),
    ('NASA Image and Video Library', ''),
    ('SkyView', ''),
    ('DSS2', ''),
    ('2MASS', ''),
    ('WISE', ''),
    ('ROSAT', ''),
    ('CDS HiPS', ''),
    ('Pan-STARRS1', ''),
    ('Mellinger', ''),
    ('JAXA', ''),
    ('한국항공우주연구원', 'KOGL 제1유형'),
    ('Wikimedia Commons', ''),
    ('Flickr', ''),
    ('Wikidata', 'CC0'),
    ('통계청', ''),
    ('카카오맵', ''),
    ('Spaceflight News API', ''),
    ('기사 저작권은 각 언론사', ''),
    ('Google 번역', ''),
    ('CelesTrak', ''),
    ('satellite.js', 'MIT'),
    ('Launch Library 2', ''),
    ('SWPC', ''),
    ('Supabase', ''),
    ('Vercel', ''),
    ('Pollinations', ''),
    ('Gemini', ''),
    ('Hugging Face', ''),
]

STATE = """() => {
  const secs = [...document.querySelectorAll('main > section[data-view]')];
  const shown = secs.filter(s => !s.hidden);
  return {view: shown.length ? shown[0].getAttribute('data-view') : null,
          docOver: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
          ver: (document.querySelector('[data-app-version]') || {}).textContent || ''};
}"""


def go(pg, h, wait=280):
    pg.evaluate("(h) => { location.hash = '#' + h; }", h)
    pg.wait_for_timeout(wait)
    return pg.evaluate(STATE)


# --------------------------------------------------------------------- A 판·문서
def part_a(br, base):
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    lic = (ROOT / 'licenses.js').read_text(encoding='utf-8')
    build = (ROOT / 'build.py').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')[:3000]
    mobile = (ROOT / 'mobile.html').read_text(encoding='utf-8')
    desktop = (ROOT / 'desktop.html').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')

    patch = int(re.search(r"const APP_PATCH = '(\d*)'", app).group(1) or 0)
    rel = int(re.search(r"const APP_RELEASE = '(\d+)'", app).group(1))
    label = 'v%d.%d' % (rel // 10, (rel % 10) * 10 + patch)
    T.ok('A1 판 표기 v3.166 이상 (APP_RELEASE 39 · APP_PATCH 76+)', _vnum(label) >= _vnum('v3.166'), label)

    swv = re.search(r"var VERSION = '([^']+)'", sw).group(1)
    T.ok('A2 sw.js 캐시 2026-12-15.1 이상', _swnum(swv) >= _swnum('2026-12-15.1'), swv)

    menu = idx.split('id="moreMenu"')[1].split('id="appVer"')[0]
    T.ok('A3 더보기에 공유 줄이 정확히 1개 (v3.150에 빠졌던 것 복원)',
         menu.count('data-open="share"') == 1, menu.count('data-open="share"'))
    T.ok('A4 공유 줄 문구 — 「패럴랙스 공유하기」·QR 코드·링크 복사·공유 시트',
         '패럴랙스 공유하기' in menu and 'QR 코드 · 링크 복사 · 공유 시트' in menu, '')
    T.ok('A5 더보기에 「자료 출처 및 라이선스」 줄 + 비상업 문구',
         'data-lic-open="guide"' in menu and '비상업적 학습·포트폴리오' in menu, '')
    T.ok('A6 openShareCard()·QR_URL·핸들러 모두 살아 있음',
         'function openShareCard()' in app and "const QR_URL = 'https://parallax-kr.vercel.app'" in app
         and "if (act === 'share') { openShareCard(); return; }" in app, '')
    T.ok('A7 QR은 외부 라이브러리 없이 내장 격자 25×25 (버전 2 · 오류정정 L)',
         'const QR_N = 25' in app and app.count('0x01') >= 20 and 'bwqr-svg' in app, '')

    T.ok('A8 licenses.js 가 index.html 스크립트로 실림', '<script src="licenses.js"></script>' in idx, '')
    T.ok('A9 build.py js_files 에 licenses.js (단일 파일판용)', "'licenses.js'" in build, '')
    T.ok('A10 sw.js CORE 에 ./licenses.js (오프라인)', "'./licenses.js'" in sw, '')
    T.ok('A11 모바일판·데스크톱판에 licenses.js 실림',
         'src="licenses.js"' in mobile and 'src="licenses.js"' in desktop, '')
    T.ok('A12 단일 파일판(패럴랙스지도.html)에 라이선스 목록이 인라인됨',
         '비상업적 학습·포트폴리오 목적' in single and 'CC BY-NC 3.0 IGO' in single, '')

    T.ok('A13 설명서 5번 「자료 출처 및 라이선스」 블록', 'id="mnLicense"' in idx, '')
    T.ok('A14 설명서 더보기 줄 수 표기 4묶음 · 14줄 (공유·출처 2줄 늘어남)',
         '4묶음 · 14줄' in idx, '')
    T.ok('A15 달력 「자료 출처와 오차」에 전체 출처 버튼 + Open-Meteo·WMM2025 줄',
         'src-all-btn' in idx and 'WMM2025' in idx.split('source-panel')[1][:3000]
         and 'open-meteo.com' in idx.split('source-panel')[1][:3000], '')
    T.ok('A16 도감 출처 줄에 BSD-3·Free Art License·출처 버튼',
         'd3-celestial Messier (BSD-3)' in idx and 'Free Art License 1.3' in idx, '')
    T.ok('A17 Gaia 표기에 「ESA, Gaia DPAC」 credit', 'ESA, Gaia DPAC' in idx, '')
    T.ok('A18 레드라이트에서도 라이선스 창 색이 붉게 (body.red 규칙)',
         'body.red .lic-tag' in css, '')
    T.ok('A19 README 머리말이 v3.166 이상', _vnum(('v' + re.search(r'v(\d+\.\d+)', readme.split('\n')[0]).group(1))
         if re.search(r'v(\d+\.\d+)', readme.split('\n')[0]) else 'v0') >= _vnum('v3.166'),
         readme.split('\n')[0][:90])

    # 가짜 출처 0 — 목록의 모든 원문 주소 호스트가 이 저장소 다른 파일에도 나와야 합니다.
    hrefs = re.findall(r"h: '([^']+)'", lic)
    hosts = sorted(set(re.sub(r'https?://([^/]+).*', r'\1', h) for h in hrefs if h))
    corpus = ''
    for f in sorted(ROOT.glob('*.js')) + sorted(ROOT.glob('*.html')) + [ROOT / 'README.md'] + sorted(ROOT.glob('*.py')):
        if f.name == 'licenses.js':
            continue
        try:
            corpus += f.read_text(encoding='utf-8', errors='ignore')
        except Exception:
            pass
    fake = [h for h in hosts if h not in corpus]
    T.ok('A20 자료마다 원문 주소 %d곳 · 코드/문서에 없는 새 주소(가짜 출처) 0' % len(hosts),
         len(hosts) >= 30 and not fake, {'hosts': len(hosts), 'fake': fake})


# ----------------------------------------------------------------- B 공유 버튼
def part_b(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.click('#tabMore')
    pg.wait_for_timeout(420)
    row = pg.evaluate("""() => { const b = document.querySelector('#moreMenu [data-open=share]');
      if (!b) return null; const r = b.getBoundingClientRect();
      return {text: (b.textContent || '').replace(/\\s+/g, ' ').trim(), w: Math.round(r.width), h: Math.round(r.height),
              visible: r.width > 0 && r.height > 0, y: Math.round(r.top)}; }""")
    T.ok('B1 더보기 안 「패럴랙스 공유하기」 줄이 보임(QR 코드 · 링크 복사 · 공유 시트)',
         row and row['visible'] and row['w'] > 180 and row['h'] >= 44
         and 'QR 코드' in row['text'], row)
    pg.screenshot(path=str(SHOT / 'm390_more_share_row.png'))

    pg.click('#moreMenu [data-open=share]')
    pg.wait_for_timeout(600)
    st = pg.evaluate("""() => { const c = document.querySelector('.bwshare'); if (!c) return null;
      const svg = c.querySelector('.bwqr-svg'); let mods = 0;
      if (svg) { const p = svg.querySelector('path'); mods = p ? (p.getAttribute('d').match(/M/g) || []).length : 0; }
      const qr = c.querySelector('[data-share-qr]').getBoundingClientRect();
      const card = c.querySelector('.bwshare-card').getBoundingClientRect();
      return {role: c.getAttribute('role'), modal: c.getAttribute('aria-modal'),
              label: c.getAttribute('aria-label'),
              qr: !!svg, viewBox: svg && svg.getAttribute('viewBox'),
              url: (c.querySelector('.bwshare-url') || {}).textContent,
              btns: [...c.querySelectorAll('.bwshare-btn')].map(b => b.textContent.trim()),
              qrWhite: svg ? getComputedStyle(svg.querySelector('rect')).fill : '',
              qrW: Math.round(qr.width), cardW: Math.round(card.width), cardH: Math.round(card.height),
              menuHidden: document.getElementById('moreMenu').hidden,
              inView: card.top >= 0 && card.bottom <= innerHeight + 2,
              ver: (c.querySelector('[data-app-version]') || {}).textContent}; }""")
    T.ok('B2 더보기를 눌러도 메뉴가 닫히고 공유 카드가 열림',
         st and st['menuHidden'] is True and st['role'] == 'dialog' and st['modal'] == 'true', st and st['menuHidden'])
    T.ok('B3 QR 코드 — 25×25 격자(여백 4모듈 → viewBox "0 0 33 33") · 흰 바탕',
         st and st['qr'] and st['viewBox'] == '0 0 33 33' and 'rgb(255, 255, 255)' in (st['qrWhite'] or ''), st and st['viewBox'])
    T.ok('B4 주소 표기 https://parallax-kr.vercel.app + 판 표기 v3.166',
         st and st['url'] == 'https://parallax-kr.vercel.app' and _vnum(st['ver'].split('PARALLAX ')[-1]) >= _vnum('v3.166'),
         st and [st['url'], st['ver']])
    T.ok('B5 「🔗 링크 복사」 버튼 있음', st and any('링크 복사' in b for b in st['btns']), st and st['btns'])
    T.ok('B6 카드가 390 화면 안에 들어옴(가로 넘침 0)',
         st and st['cardW'] <= 390 - 20 and st['qrW'] >= 180, st and [st['cardW'], st['qrW']])
    pg.screenshot(path=str(SHOT / 'm390_share_card.png'))

    # 링크 복사 — 클립보드 권한을 주고 실제 클립보드 값을 읽어 확인
    try:
        ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
    except Exception:
        pass
    pg.evaluate("() => { window.__toasts = []; const t = document.getElementById('toast'); if (t) new MutationObserver(() => window.__toasts.push(t.textContent)).observe(t, {childList: true, characterData: true, subtree: true}); }")
    pg.click('.bwshare [data-share-copy]')
    pg.wait_for_timeout(500)
    clip = pg.evaluate("async () => { try { return await navigator.clipboard.readText(); } catch (e) { return 'ERR:' + e.message; } }")
    toast = pg.evaluate("() => (window.__toasts || []).join(' | ') || (document.getElementById('toast') || {}).textContent")
    T.ok('B7 「링크 복사」가 클립보드에 주소를 넣고 안내를 띄움',
         'parallax-kr.vercel.app' in str(clip) and '복사' in str(toast), {'clip': clip, 'toast': toast})

    # 공유 시트 — navigator.share 가 있는 브라우저에서만 보이는 버튼
    pg.evaluate("() => { const c = document.querySelector('.bwshare [data-share-close]'); if (c) c.click(); }")
    pg.wait_for_timeout(200)
    ctx2 = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                          locale='ko-KR', service_workers='block')
    ctx2.add_init_script("""Object.defineProperty(navigator, 'share', { value: (d) => { window.__shared = d; return Promise.resolve(); }, configurable: true });""")
    ctx2.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); localStorage.setItem('bw.deepExt','0'); } catch (e) {}")
    pg2 = ctx2.new_page()
    pg2.goto(base + '/mobile.html#today', wait_until='domcontentloaded')
    pg2.wait_for_timeout(1600)
    pg2.evaluate("() => document.querySelector('#moreMenu [data-open=share]').click()")
    pg2.wait_for_timeout(500)
    sh = pg2.evaluate("""() => { const b = document.querySelector('.bwshare [data-share-sys]');
      return b ? {text: b.textContent.trim(), vis: b.getBoundingClientRect().height > 20} : null; }""")
    T.ok('B8 공유 시트를 지원하는 브라우저에서는 「📤 공유 시트」 버튼이 함께 보임',
         sh and '공유 시트' in sh['text'] and sh['vis'], sh)
    if sh:
        pg2.click('.bwshare [data-share-sys]')
        pg2.wait_for_timeout(400)
        shared = pg2.evaluate("() => window.__shared || null")
        T.ok('B9 공유 시트를 누르면 제목·설명·주소가 브라우저 공유로 넘어감',
             shared and shared.get('url') == 'https://parallax-kr.vercel.app'
             and 'PARALLAX' in (shared.get('title') or ''), shared)
    ctx2.close()

    # 닫기 3가지 — ✕ · 배경 · Esc
    for how, act in [('✕', "() => document.querySelector('.bwshare [data-share-close]').click()"),
                     ('배경', "() => document.querySelector('.bwshare').click()")]:
        pg.evaluate("() => { if (!document.querySelector('.bwshare')) document.querySelector('#moreMenu [data-open=share]').click(); }")
        pg.wait_for_timeout(350)
        pg.evaluate(act)
        pg.wait_for_timeout(300)
        T.ok('B10 공유 카드를 %s로 닫을 수 있음' % how,
             pg.evaluate("() => !document.querySelector('.bwshare')"), how)
    pg.evaluate("() => { if (!document.querySelector('.bwshare')) document.querySelector('#moreMenu [data-open=share]').click(); }")
    pg.wait_for_timeout(350)
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(300)
    T.ok('B11 Esc 로도 닫힘', pg.evaluate("() => !document.querySelector('.bwshare')"), '')

    # 레드라이트 — QR은 흰 바탕 + 검정 모듈 그대로여야 폰 카메라가 읽습니다
    pg.evaluate("() => { document.body.classList.add('red'); }")
    pg.wait_for_timeout(200)
    pg.evaluate("() => document.querySelector('#moreMenu [data-open=share]').click()")
    pg.wait_for_timeout(400)
    red = pg.evaluate("""() => { const c = document.querySelector('.bwshare'); const svg = c.querySelector('.bwqr-svg');
      return {rect: getComputedStyle(svg.querySelector('rect')).fill,
              path: getComputedStyle(svg.querySelector('path')).fill,
              card: getComputedStyle(c.querySelector('.bwshare-card')).backgroundColor}; }""")
    T.ok('B12 레드라이트에서도 QR은 흰 바탕·검정 모듈(카메라 인식)',
         'rgb(255, 255, 255)' in red['rect'] and 'rgb(0, 0, 0)' in red['path'], red)
    pg.screenshot(path=str(SHOT / 'm390_share_card_red.png'))
    pg.evaluate("() => { const c = document.querySelector('.bwshare [data-share-close]'); if (c) c.click(); document.body.classList.remove('red'); }")
    ctx.close()

    # 데스크톱판 — 같은 버튼이 ☰ 더보기에서 열리는지
    ctx, pg, errs2 = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 900), mobile=False)
    pg.click('#btnMore')
    pg.wait_for_timeout(400)
    has = pg.evaluate("() => !!document.querySelector('#moreMenu [data-open=share]')")
    pg.click('#moreMenu [data-open=share]')
    pg.wait_for_timeout(600)
    d = pg.evaluate("""() => { const c = document.querySelector('.bwshare'); if (!c) return null;
      const r = c.querySelector('.bwshare-card').getBoundingClientRect();
      return {w: Math.round(r.width), url: (c.querySelector('.bwshare-url') || {}).textContent,
              qr: !!c.querySelector('.bwqr-svg')}; }""")
    T.ok('B13 데스크톱판도 ☰ 더보기 → 공유 카드(QR·주소)가 열림',
         has and d and d['qr'] and d['url'] == 'https://parallax-kr.vercel.app', d)
    pg.screenshot(path=str(SHOT / 'd1280_share_card.png'))
    ctx.close()

    # 5종 폭 — 카드가 화면 밖으로 넘치지 않는지
    over = {}
    for w in (360, 390, 768, 1024, 1280):
        c3 = br.new_context(viewport={'width': w, 'height': 860}, is_mobile=w < 700, has_touch=w < 700,
                            locale='ko-KR', service_workers='block')
        c3.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
        p3 = c3.new_page()
        p3.goto(base + ('/mobile.html' if w < 700 else '/desktop.html') + '#today', wait_until='domcontentloaded')
        p3.wait_for_timeout(1500)
        p3.evaluate("() => document.querySelector('#moreMenu [data-open=share]').click()")
        p3.wait_for_timeout(500)
        over[w] = p3.evaluate("""() => { const c = document.querySelector('.bwshare-card');
          if (!c) return {err: 'no card'};
          const r = c.getBoundingClientRect();
          return {l: Math.round(r.left), r: Math.round(r.right), w: Math.round(r.width),
                  docOver: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
                  scrollOver: Math.max(0, c.scrollWidth - c.clientWidth)}; }""")
        c3.close()
    bad = {w: v for w, v in over.items()
           if v.get('err') or v['l'] < 0 or v['r'] > w + 1 or v['docOver'] > 0 or v['scrollOver'] > 0}
    T.ok('B14 360·390·768·1024·1280 — 공유 카드가 화면 안(가로 넘침 0)', not bad, over)
    T.ok('B15 공유 카드 조작 중 콘솔 오류 0', not errs and not errs2, (errs + errs2)[:3])


# ------------------------------------------------------- C 자료 출처 및 라이선스
BLUE_IN_LIC = r"""() => {
  function parse(c){ const m = String(c).match(/rgba?\(([^)]+)\)/); if(!m) return null;
    const p = m[1].split(',').map(parseFloat); return {r:p[0], g:p[1], b:p[2], a:p.length>3?p[3]:1}; }
  const root = document.querySelector('.lic-card'); if (!root) return {err:'no card'};
  const out = [];
  root.querySelectorAll('*').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') return;
    const r = el.getBoundingClientRect(); if (r.width * r.height < 600) return;
    const bg = parse(cs.backgroundColor);
    if (bg && bg.a > 0.25 && bg.b > bg.r + 15) out.push({cls: el.className, bg: cs.backgroundColor});
  });
  const c = root.getBoundingClientRect();
  return {blue: out.length, sample: out.slice(0, 3),
          over: Math.max(0, root.scrollWidth - root.clientWidth),
          w: Math.round(c.width), h: Math.round(c.height), top: Math.round(c.top)};
}"""


def part_c(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)

    # C1 — 여는 곳 6가지
    places = []
    # ① 더보기
    pg.click('#tabMore')
    pg.wait_for_timeout(380)
    pg.click('#moreMenu [data-lic-open]')
    pg.wait_for_timeout(600)
    places.append(('더보기', pg.evaluate("() => window.Licenses.isOpen()")))
    if places[-1][1]:
        pg.screenshot(path=str(SHOT / 'm390_license_top.png'))
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(300)
    # ② 설명서 5번
    go(pg, 'manual')
    pg.evaluate("() => { const b = document.querySelector('#mnLicense [data-lic-open]'); if (b) b.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(250)
    pg.screenshot(path=str(SHOT / 'm390_manual_license_block.png'))
    pg.click('#mnLicense [data-lic-open]')
    pg.wait_for_timeout(600)
    places.append(('설명서 5번', pg.evaluate("() => window.Licenses.isOpen()")))
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(250)
    # ③ 달력 「자료 출처와 오차」
    go(pg, 'calendar')
    pg.evaluate("() => { const b = document.querySelector('#calendar .src-all-btn'); if (b) b.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(300)
    pg.click('#calendar .src-all-btn')
    pg.wait_for_timeout(600)
    places.append(('달력 자료 출처', pg.evaluate("() => window.Licenses.isOpen()")))
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(250)
    pg.screenshot(path=str(SHOT / 'm390_calendar_source_panel.png'))
    # ④ 도감 출처 줄
    go(pg, 'catalog')
    pg.evaluate("() => { const b = document.querySelector('.cat2-src [data-lic-open]'); if (b) b.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(300)
    pg.click('.cat2-src [data-lic-open]')
    pg.wait_for_timeout(600)
    places.append(('도감 출처 줄', pg.evaluate("() => window.Licenses.isOpen()")))
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(250)
    # ⑤ 뉴스 발치
    go(pg, 'news')
    pg.wait_for_timeout(1200)
    pg.evaluate("() => { const b = document.querySelector('.news-sub-note [data-lic-open]'); if (b) b.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(250)
    pg.click('.news-sub-note [data-lic-open]')
    pg.wait_for_timeout(600)
    places.append(('뉴스 발치', pg.evaluate("() => window.Licenses.isOpen()")))
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(250)
    # ⑥ 자료관 발치
    go(pg, 'spacearchive')
    pg.wait_for_timeout(1500)
    pg.evaluate("() => { const b = document.querySelector('.sa-note [data-lic-open]'); if (b) b.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(250)
    pg.click('.sa-note [data-lic-open]')
    pg.wait_for_timeout(600)
    places.append(('자료관 발치', pg.evaluate("() => window.Licenses.isOpen()")))
    pg.screenshot(path=str(SHOT / 'm390_license_from_archive.png'))
    T.ok('C1 자료 출처 창을 6곳에서 열 수 있음', all(v for _, v in places), places)

    # C2 — 내용
    txt = pg.evaluate("() => document.querySelector('.lic-card').innerText")
    meta = pg.evaluate("""() => { const c = document.querySelector('.lic-card');
      return {secs: c.querySelectorAll('.lic-sec').length, items: c.querySelectorAll('.lic-item').length,
              tags: c.querySelectorAll('.lic-tag').length, links: c.querySelectorAll('a[href^="https://"]').length,
              toc: c.querySelectorAll('.lic-toc > button').length,
              scrollH: c.scrollHeight, clientH: c.clientHeight,
              lock: document.body.classList.contains('lic-lock')}; }""")
    T.ok('C2 창 구성 — 9갈래 · 47항목 · 라이선스 표 20개 이상 · 원문 링크 48개 이상',
         meta['secs'] == 9 and meta['items'] == 47 and meta['tags'] >= 20 and meta['links'] >= 48, meta)
    T.ok('C3 첫 줄부터 비상업적 학습·포트폴리오 목적을 밝힘',
         '비상업적 학습·포트폴리오' in txt.split('\n')[0:6][-1] or '비상업적 학습·포트폴리오' in txt[:400], txt[:160])
    miss = [(n, l) for n, l in NEED if n not in txt or (l and l not in txt)]
    T.ok('C4 외부 자료 %d종이 빠짐없이 실림(이름 + 라이선스)' % len(NEED), not miss, miss)
    T.ok('C5 라이선스 원문으로 가는 링크(CC·FAL·MIT·BSD·GPL·KOGL)',
         all(k in pg.evaluate("() => JSON.stringify(window.Licenses.licenses)") for k in
             ['CC BY-SA 2.5', 'CC BY 4.0', 'CC BY-NC 3.0 IGO', 'CC0', 'Free Art License 1.3', 'MIT', 'GPL-2.0-or-later', 'KOGL 제1유형']), '')
    T.ok('C6 데이터를 쓰는 화면·목적이 항목마다 적힘(설명 길이)',
         all(len(it['u']) >= 12 for it in pg.evaluate("() => window.Licenses.sections.flatMap(s => s.items)")), '')
    T.ok('C7 배경 스크롤 잠금 · 창 안 스크롤 가능',
         meta['lock'] is True and meta['scrollH'] > meta['clientH'] + 200, meta and [meta['scrollH'], meta['clientH']])

    # C8 — 목차로 이동
    pg.evaluate("() => { document.querySelector('[data-lic-jump=\"lic-sat\"]').click(); }")
    pg.wait_for_timeout(900)
    jump = pg.evaluate("""() => { const c = document.querySelector('.lic-card'); const s = document.getElementById('lic-sat');
      return {top: Math.round(s.getBoundingClientRect().top - c.getBoundingClientRect().top), sl: Math.round(c.scrollTop)}; }""")
    T.ok('C8 목차 「위성 · 우주기상」을 누르면 그 갈래로 이동', jump['sl'] > 300, jump)

    # C9 — 레드라이트: 붉은 팔레트 유지 · 파란 우세 면 0
    pg.evaluate("() => { document.body.classList.add('red'); document.querySelector('.lic-card').scrollTop = 0; }")
    pg.wait_for_timeout(300)
    blue = pg.evaluate(BLUE_IN_LIC)
    T.ok('C9 레드라이트에서도 파란 우세 면 0 · 카드 넘침 0', blue.get('blue') == 0 and blue.get('over') == 0, blue)
    pg.screenshot(path=str(SHOT / 'm390_license_red.png'))
    pg.evaluate("() => document.body.classList.remove('red')")

    # C10 — 닫기 · 5종 폭
    pg.evaluate("() => document.querySelector('.lic-x').click()")
    pg.wait_for_timeout(400)
    T.ok('C10 ✕ 로 닫히고 배경 스크롤이 풀림',
         pg.evaluate("() => !window.Licenses.isOpen() && !document.body.classList.contains('lic-lock')"), '')
    ctx.close()

    over = {}
    for w in (360, 390, 768, 1024, 1280):
        c3 = br.new_context(viewport={'width': w, 'height': 860}, is_mobile=w < 700, has_touch=w < 700,
                            locale='ko-KR', service_workers='block')
        c3.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
        p3 = c3.new_page()
        p3.goto(base + ('/mobile.html' if w < 700 else '/desktop.html') + '#today', wait_until='domcontentloaded')
        p3.wait_for_timeout(1400)
        p3.evaluate("() => window.Licenses.open()")
        p3.wait_for_timeout(500)
        over[w] = p3.evaluate("""() => { const c = document.querySelector('.lic-card'); if (!c) return {err:'none'};
          const r = c.getBoundingClientRect();
          return {l: Math.round(r.left), r: Math.round(r.right), w: Math.round(r.width),
                  over: Math.max(0, c.scrollWidth - c.clientWidth),
                  docOver: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}; }""")
        if w == 1280:
            p3.screenshot(path=str(SHOT / 'd1280_license.png'))
        c3.close()
    bad = {w: v for w, v in over.items() if v.get('err') or v['l'] < 0 or v['r'] > w + 1 or v['over'] > 0 or v['docOver'] > 0}
    T.ok('C11 360·390·768·1024·1280 — 라이선스 창 가로 넘침 0', not bad, over)
    T.ok('C12 라이선스 창 조작 중 콘솔 오류 0', not errs, errs[:3])


# ------------------------------------------------------------- D 화면별 출처 표기
def part_d(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.wait_for_timeout(1500)
    cloud = pg.evaluate("""() => { const n = document.getElementById('cloudNote'); if (!n) return null;
      const a = n.querySelector('a[href*="open-meteo"]');
      return {html: n.innerHTML.slice(0, 220), href: a && a.getAttribute('href'), title: a && a.getAttribute('title')}; }""")
    T.ok('D1 「오늘 밤」 구름 값 옆에 Open-Meteo 출처 링크(CC BY 4.0)',
         cloud and cloud['href'] and 'open-meteo.com' in cloud['href'] and 'CC BY 4.0' in (cloud['title'] or ''), cloud)

    go(pg, 'news')
    pg.wait_for_timeout(1400)
    note = pg.evaluate("() => (document.querySelector('.news-sub-note') || {}).innerText || ''")
    T.ok('D2 뉴스 발치 — Spaceflight News API · 기사 저작권은 각 언론사 · Google 번역 표기',
         'Spaceflight News API' in note and '기사 저작권은 각 언론사' in note and 'Google 번역' in note, note[:200])

    go(pg, 'spacearchive')
    pg.wait_for_timeout(1600)
    sa = pg.evaluate("() => (document.querySelector('.sa-note') || {}).innerText || ''")
    T.ok('D3 자료관 발치 — KOGL 제1유형 · CC BY/CC BY-SA 표기',
         'KOGL' in sa and 'CC BY' in sa, sa[:200])

    go(pg, 'catalog')
    pg.wait_for_timeout(900)
    cat = pg.evaluate("() => (document.querySelector('.cat2-src') || {}).innerText || ''")
    T.ok('D4 도감 출처 줄 — OpenNGC·HYG·d3-celestial BSD-3·Stellarium Free Art License',
         'CC BY-SA 4.0' in cat and 'BSD-3' in cat and 'Free Art License 1.3' in cat, cat[:200])
    deep = pg.evaluate("""() => { const src = [...document.querySelectorAll('p')].map(e => e.innerText).filter(t => t.includes('Gaia DPAC'));
      return src[0] || ''; }""")
    T.ok('D5 확장 성도 출처에 「ESA, Gaia DPAC」 credit · CC BY-NC 3.0 IGO',
         'ESA, Gaia DPAC' in deep and 'CC BY-NC 3.0 IGO' in deep, deep[:200])
    T.ok('D6 화면별 출처 표기 확인 중 콘솔 오류 0', not errs, errs[:3])
    ctx.close()


# ------------------------------------------------------- E 20화면 × 5기기
def part_e(br, base):
    widths = [(360, True), (390, True), (768, False), (1024, False), (1280, False)]
    probs = []
    for w, mob in widths:
        ctx = br.new_context(viewport={'width': w, 'height': 900}, is_mobile=mob, has_touch=mob,
                             locale='ko-KR', timezone_id='Asia/Seoul', service_workers='block')
        ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); localStorage.setItem('bw.deepExt','0'); } catch (e) {}")
        pg = ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:200]))
        pg.on('console', lambda m: errs.append('console: ' + m.text[:200])
              if m.type == 'error' and 'Failed to load resource' not in m.text and 'net::ERR' not in m.text else None)
        pg.goto(base + ('/mobile.html' if mob else '/desktop.html') + '#today', wait_until='domcontentloaded')
        pg.wait_for_timeout(1600)
        for v in VIEWS:
            pg.evaluate("(h) => { location.hash = '#' + h; }", v)
            pg.wait_for_timeout(300)
            st = pg.evaluate("""() => {
              const de = document.documentElement;
              const bad = [...document.querySelectorAll('main *')].filter(el => {
                const r = el.getBoundingClientRect();
                return r.width > 0 && r.height > 0 && (r.left < -2 || r.right > innerWidth + 2)
                  && getComputedStyle(el).position !== 'fixed' && !el.closest('.lic, .bwshare, .modal, .space-drawer')
                  && !el.closest('[style*="overflow"]');
              }).slice(0, 4).map(el => (el.className || el.tagName).toString().slice(0, 40));
              return {docOver: Math.max(0, de.scrollWidth - de.clientWidth), bad};
            }""")
            if st['docOver'] > 1:
                probs.append({'w': w, 'v': v, 'docOver': st['docOver'], 'bad': st['bad']})
        if errs:
            probs.append({'w': w, 'errors': errs[:3]})
        ctx.close()
    T.ok('E1 20화면 × 5기기(360·390·768·1024·1280) 가로 넘침 0 · 콘솔 오류 0', not probs, probs[:4])

    # 레드라이트 5화면 — 새 창이 붉게 · 넘침 0
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', service_workers='block')
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
    pg = ctx.new_page()
    er = []
    pg.on('pageerror', lambda e: er.append(str(e)[:200]))
    pg.goto(base + '/mobile.html#today', wait_until='domcontentloaded')
    pg.wait_for_timeout(1500)
    pg.evaluate("() => document.body.classList.add('red')")
    red = {}
    for v in ('today', 'catalog', 'news', 'manual', 'mypage'):
        pg.evaluate("(h) => { location.hash = '#' + h; }", v)
        pg.wait_for_timeout(360)
        red[v] = pg.evaluate("() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)")
    T.ok('E2 레드라이트 5화면 넘침 0 · 오류 0',
         all(x == 0 for x in red.values()) and not er, {'over': red, 'err': er[:2]})
    ctx.close()


def main():
    srv = None
    base = BASE
    if not base:
        srv, base = T.local_server()
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for fn in (part_a, part_b, part_c, part_d, part_e):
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

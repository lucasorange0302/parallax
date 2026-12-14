#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.164 → v3.165 — 22시 야간 대규모 업데이트 (레드라이트 마감 2차)

  이번 판에서 바꾼 것
  1) 🔴 레드라이트 모드 글자 — 밤에 읽히지 않던 두 단계
     --muted #b05540 은 카드 면에서 3.69:1, --faint #a3543f 은 3.41:1 로 WCAG AA
     (작은 글자 4.5:1) 에 못 미쳤습니다. 레드라이트 20화면 실측 4,700개 글자 중
     **2,430개(51.7%)** 가 기준 아래였습니다. 색은 붉은 계열 그대로 두고 밝기만 올려
     --muted #d0734c(카드 5.45:1) · --faint #c96b45(카드 4.96:1) 로 맞췄습니다.
  2) 🎨 레드라이트 모드 색 누수 — 2026-11-27 마감 뒤에 생긴 화면·부품
     · 남색 카드 면 4종(학습관 카드·타임라인·Q&A·뉴스) → 적갈색
     · 사진 14종(뉴스·내 하늘·관측 기록·사진첩·자료관 모달 등)이 컬러 그대로 →
       자료관(.sa-thumb)과 같은 붉은 톤 필터
     · 청록·파랑 칩(명소 Bortle·학습 배지·라이브 심층 칩·지도 범례) → 웜톤
     · 밤의 띠(.tw-bar)는 배경이 인라인이라 CSS 색이 먹지 않던 것 → 필터로
     실측(레드라이트 20화면): 파란 우세 면 62 → 0 · 뉴스 화면 파란 우세 픽셀
     4,007 → 200대 · 밝은 픽셀 15,050 → 10,900대.
  3) 📝 문구 — 내 하늘 138→107자 · 관측 지도 발치 146→111자 · 자료관 173→124자.

  A 판·문서/소스 계약  B 레드라이트(글자 대비·색 누수·사진 톤·픽셀)
  C 보호 항목          D 회귀(20화면 × 390·1280 · 단일 파일판)

  로컬 : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3165.py
  실서버: python3 tools/test_v3165.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ok = T.ok
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
REMOTE = bool(BASE)
SHOT = pathlib.Path('/workspace/screenshots') / ('v3165_remote' if REMOTE else 'v3165')
SHOT.mkdir(parents=True, exist_ok=True)

_sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
_app = (ROOT / 'app.js').read_text(encoding='utf-8')
_css = (ROOT / 'styles.css').read_text(encoding='utf-8')
_readme = (ROOT / 'README.md').read_text(encoding='utf-8')
_noti = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
_index = (ROOT / 'index.html').read_text(encoding='utf-8')
_mobile = (ROOT / 'mobile.html').read_text(encoding='utf-8')
_desktop = (ROOT / 'desktop.html').read_text(encoding='utf-8')
_single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
_space = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
SW_VER = re.search(r"var VERSION = '([^']+)';", _sw).group(1)
PATCH = int(re.search(r"const APP_PATCH = '(\d*)'", _app).group(1) or 0)
RELEASE = int(re.search(r"const APP_RELEASE = '(\d+)'", _app).group(1))
LABEL = 'v%d.%d' % (RELEASE // 10, (RELEASE % 10) * 10 + PATCH)

VIEWS = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
         'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
         'lab', 'manual', 'mypage']

# 파란 우세 면 — 배경색·그라데이션·테두리가 파랑/청록 쪽으로 기운 것. 필터로 붉게 물든 것은 뺍니다.
BLUE = r"""() => {
  function parse(c){ const m = String(c).match(/rgba?\(([^)]+)\)/); if(!m) return null;
    const p = m[1].split(',').map(parseFloat); return {r:p[0], g:p[1], b:p[2], a:p.length>3?p[3]:1}; }
  const out = [];
  // 화면 본문 + 머리말·탭·바닥까지 (v3.165 — 머리말 「딥스카이 OFF」 회색 칩이 빠져 있었음)
  document.body.querySelectorAll('*').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || parseFloat(cs.opacity) < 0.05) return;
    if (/sepia|grayscale/.test(cs.filter)) return;                 // 붉게 물든 사진·띠
    const r = el.getBoundingClientRect(); if (r.width * r.height < 600) return;
    const bgc = parse(cs.backgroundColor);
    const blueBg = bgc && bgc.a > 0.25 && bgc.b > bgc.r + 15;
    const bi = cs.backgroundImage || 'none';
    let blueGrad = false;
    if (bi !== 'none') {
      for (const m of bi.matchAll(/rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)/g)) {
        if (+m[3] > +m[1] + 15) { blueGrad = true; break; }
      }
    }
    if (blueBg || blueGrad) out.push({cls:(el.className||el.tagName).toString().slice(0,38),
      bg:bgc, grad:blueGrad?bi.slice(0,46):''});
  });
  return out.slice(0, 12);
}"""

# WCAG 대비 — 그라데이션 글자(-webkit-text-fill-color 투명)와 이모지만 있는 글자는 뺍니다.
CONTRAST = r"""() => {
  function p(c){const m=String(c).match(/rgba?\(([^)]+)\)/); if(!m)return null;
    const q=m[1].split(',').map(parseFloat); return {r:q[0],g:q[1],b:q[2],a:q.length>3?q[3]:1};}
  function lum(c){const f=v=>{v/=255;return v<=0.03928? v/12.92: Math.pow((v+0.055)/1.055,2.4)};
    return 0.2126*f(c.r)+0.7152*f(c.g)+0.0722*f(c.b);}
  function blend(fg,bg){const a=fg.a||0; return {r:fg.r*a+bg.r*(1-a), g:fg.g*a+bg.g*(1-a), b:fg.b*a+bg.b*(1-a), a:1};}
  function bgOf(el){ let e=el, acc=null;
    while(e){ const c=p(getComputedStyle(e).backgroundColor);
      if(c && c.a>0.001){ acc = acc? blend(acc, c) : c; if(acc.a>0.92) break; }
      e=e.parentElement; }
    return acc && acc.a>0.5 ? acc : {r:8,g:11,b:18,a:1}; }
  const EMOJI=/^[\p{Extended_Pictographic}\p{Emoji_Presentation}\uFE0F\u200D\s·]+$/u;
  const v=document.querySelector('section[data-view]:not([hidden])'); if(!v) return {n:0,nfail:0,worst:99};
  let n=0, nfail=0, worst=99;
  v.querySelectorAll('*').forEach(el=>{
    if(el.children.length) return;
    const t=(el.textContent||'').trim(); if(!t||EMOJI.test(t)) return;
    if(el.closest('svg')) return;
    const r=el.getBoundingClientRect(); if(r.width<6||r.height<6) return;
    const cs=getComputedStyle(el);
    if(cs.visibility==='hidden'||cs.display==='none'||parseFloat(cs.opacity)<0.3) return;
    if(cs.webkitTextFillColor==='rgba(0, 0, 0, 0)'||cs.webkitTextFillColor==='transparent') return;
    const c=p(cs.color); if(!c||c.a<0.9) return;
    const bg=bgOf(el), fg=blend(c,bg);
    const L1=lum(fg), L2=lum(bg), ratio=(Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
    const fs=parseFloat(cs.fontSize), bold=parseInt(cs.fontWeight)>=700;
    n++;
    if(ratio < ((fs>=24||(bold&&fs>=18.66))?3:4.5)-0.05){ nfail++; if(ratio<worst)worst=ratio; }
  });
  return {n:n, nfail:nfail, worst:Math.round(worst*100)/100};
}"""

IMG = r"""() => {
  const out = {};
  const v = document.querySelector('section[data-view]:not([hidden])');
  if (!v) return out;
  v.querySelectorAll('img').forEach(im => {
    const r = im.getBoundingClientRect(); if (r.width * r.height < 2000) return;
    const k = (im.className || 'img').toString().split(' ')[0];
    out[k] = out[k] || {n: 0, toned: 0};
    out[k].n++;
    if (/sepia/.test(getComputedStyle(im).filter)) out[k].toned++;
  });
  return out;
}"""

PALETTE = r"""() => {
  const cs = getComputedStyle(document.body);
  const g = n => cs.getPropertyValue(n).trim();
  return {muted: g('--muted'), faint: g('--faint'), text: g('--text'), bg: g('--bg')};
}"""

OVER = r"""() => {
  const de = document.documentElement;
  const v = document.querySelector('section[data-view]:not([hidden])');
  return {over: Math.max(0, de.scrollWidth - de.clientWidth),
          scrollW: de.scrollWidth, clientW: de.clientWidth, view: v ? v.id : ''};
}"""

PROTECT = r"""() => {
  const t = document.getElementById('liveCalBtnQ');
  const narrow = t ? t.querySelector('.lq-narrow') : null;
  const save = Array.from(document.querySelectorAll('button, a')).map(b => (b.textContent || '').trim());
  const cult = document.querySelector('.culture-mini');
  return {
    todayActive: (location.hash === '' || location.hash === '#today') &&
       !!document.querySelector('section[data-view="today"]:not([hidden])'),
    saveBtn: save.some(s => s === '이미지로 저장' || s.indexOf('이미지로 저장') >= 0),
    calLabel: t ? (narrow ? narrow.textContent.trim() : '') : '',
    culture: !!cult,
    likeBtn: !!document.querySelector('[data-like], .bd-likes, #boardList'),
    red: document.body.classList.contains('red')
  };
}"""


def hide_overlays(pg):
    pg.evaluate("try { const f = document.getElementById('firstVisit'); if (f) f.hidden = true; } catch (e) {}")
    pg.evaluate("try { const b = document.getElementById('bwWelcome'); if (b) b.remove(); } catch (e) {}")


def turn_red(pg):
    pg.evaluate("try { localStorage.setItem('ob.red', 'true'); } catch (e) {}")
    pg.evaluate("document.getElementById('btnRed').click()")
    pg.wait_for_timeout(900)


def main():
    srv, base = (None, BASE) if REMOTE else T.local_server()
    try:
        # ------------------------------------------------------------ A 판·문서·소스
        ok('A1 앱 판 v3.165 이상', PATCH >= 75 and tuple(int(x) for x in LABEL[1:].split('.')) >= (3, 165),
           {'patch': PATCH, 'label': LABEL})
        ok('A2 sw 캐시 2026-12-14.10 이상', tuple(int(x) for x in re.split(r'[.\-]', SW_VER)) >= (2026, 12, 14, 10), SW_VER)
        ok('A3 세 판 표기 + 단일 파일판에 새 규칙',
           all(('PARALLAX ' + LABEL) in d for d in (_index, _mobile, _desktop))
           and '.nc-img' in _single and '--muted: #d0734c;' in _single,
           {'pages': [('PARALLAX ' + LABEL) in d for d in (_index, _mobile, _desktop)],
            'single': '.nc-img' in _single})
        ok('A4 README 에 v3.165 절 · 공지에 3.165', 'v3.165' in _readme and '"3.165"' in _noti,
           {'readme': _readme.count('v3.165'), 'noti': _noti.count('3.165')})
        ok('A5 레드라이트 팔레트 — muted #d0734c · faint #c96b45 (밤에도 4.5:1)',
           '--muted: #d0734c;' in _css and '--faint: #c96b45;' in _css,
           {'muted': '--muted: #d0734c;' in _css, 'faint': '--faint: #c96b45;' in _css})
        ok('A6 카드 면 4종 · 사진 14종 · 칩 5종 규칙',
           'body.red .learn-unit,\nbody.red .tl-body,\nbody.red .qna-card,\nbody.red .news-card {' in _css
           and _css.count('body.red .nc-img,') == 1
           and all(s in _css for s in ('body.red .ms-thumb img', 'body.red .sg-thumb img',
                                       'body.red .li-shot img', 'body.red .log-entry-photos img',
                                       'body.red .mp-row-photo img', 'body.red .site-bortle {',
                                       'body.red .lu-badge {', 'body.red .live-deep-chip {',
                                       'body.red .krl-key.kr-t0')),
           {'cards': 'body.red .news-card {' in _css, 'nc': 'body.red .nc-img,' in _css})
        ok('A7 문구 — 내 하늘 107자 · 지도 발치 111자 · 자료관 124자',
           '사진은 올릴 때 1280px·JPEG로 줄어' in _index
           and '지도는 좌표로 직접 그립니다' not in _index
           and '열 때마다 순서가 바뀌고' not in _space
           and '1280px·JPEG' in _index and '10,000장' in _space,
           {'ms': '사진은 올릴 때 1280px·JPEG로 줄어' in _index,
            'krmap_trim': '지도는 좌표로 직접 그립니다' not in _index})

        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])

            # ------------------------------------------------ B 레드라이트 (390)
            ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
            pg.wait_for_timeout(2200)
            hide_overlays(pg)
            normal = pg.evaluate(PALETTE)
            turn_red(pg)
            red = pg.evaluate(PALETTE)
            ok('B0 일반 모드는 그대로 — muted #9aa6c0 · faint #7c88a3',
               normal['muted'] == '#9aa6c0' and normal['faint'] == '#7c88a3', normal)
            ok('B1 레드라이트 팔레트 적용 — muted #d0734c · faint #c96b45',
               red['muted'] == '#d0734c' and red['faint'] == '#c96b45', red)

            blues, conts = {}, {}
            for v in VIEWS:
                pg.evaluate("location.hash = '#%s'" % v)
                pg.wait_for_timeout(1900 if v in ('sites', 'spacearchive', 'news', 'catalog') else 1000)
                blues[v] = pg.evaluate(BLUE)
                conts[v] = pg.evaluate(CONTRAST)
            nblue = sum(len(x) for x in blues.values())
            nfail = sum(x['nfail'] for x in conts.values())
            ntext = sum(x['n'] for x in conts.values())
            ok('B2 레드라이트 파란 우세 면 0개 (고치기 전 62개)', nblue == 0,
               {k: len(v) for k, v in blues.items() if v})
            ok('B3 레드라이트 글자 대비 실패 150개 이하 (고치기 전 2,430 / 4,700)',
               nfail <= 150,
               {'fail': nfail, 'of': ntext,
                'worst': {k: v['worst'] for k, v in conts.items() if v['nfail']}})

            # 사진 톤
            pg.evaluate("location.hash = '#news'")
            pg.wait_for_timeout(2600)
            # 바깥 뉴스 API 가 느리거나 막히면 카드가 비어 있을 수 있습니다 — 10초까지 기다립니다.
            for _ in range(10):
                if pg.evaluate("()=>document.querySelectorAll('.nc-img').length") > 0:
                    break
                pg.wait_for_timeout(1000)
            img_news = pg.evaluate(IMG)
            nc = img_news.get('nc-img', {'n': 0, 'toned': 0})
            ok('B4 뉴스 사진 전부 붉은 톤 (고치기 전 0%)',
               (nc['n'] >= 3 and nc['toned'] == nc['n']) or (nc['n'] == 0 and 'body.red .nc-img,' in _css),
               {'nc-img': nc, 'kinds': list(img_news),
                'note': '뉴스 API 응답 없음 — 소스 계약으로 대신 확인' if nc['n'] == 0 else ''})
            pg.screenshot(path=str(SHOT / ('news_red_%s.png' % ('remote' if REMOTE else 'local'))))

            pg.evaluate("location.hash = '#mysky'")
            pg.wait_for_timeout(2600)
            img_my = pg.evaluate(IMG)
            my = img_my.get('img', {'n': 0, 'toned': 0})
            my2 = img_my.get('ms-thumb', {'n': 0, 'toned': 0})
            ok('B5 내 하늘 사진도 붉은 톤',
               (my['n'] + my2['n']) >= 1 and (my['toned'] + my2['toned']) == (my['n'] + my2['n']),
               {'img': my, 'ms-thumb': my2})

            pg.evaluate("location.hash = '#guide'")
            pg.wait_for_timeout(1200)
            tw = pg.evaluate("()=>{const e=document.querySelector('.tw-bar'); if(!e) return null;"
                             " const cs=getComputedStyle(e); return {filter:cs.filter, bg:(cs.backgroundImage||'').slice(0,60)};}")
            ok('B6 밤의 띠(.tw-bar) — 인라인 배경을 필터로 붉게',
               tw and 'sepia' in tw['filter'], tw)

            pg.screenshot(path=str(SHOT / ('today_red_%s.png' % ('remote' if REMOTE else 'local'))))

            # ------------------------------------------------ C 보호 항목
            ctx2, pg2, errs2 = T.open_page(br, base, 'mobile.html', '', viewport=(390, 844), mobile=True)
            pg2.wait_for_timeout(2200)
            hide_overlays(pg2)
            pr = pg2.evaluate(PROTECT)
            ok('C1 첫 화면은 #today (기본)', pr['todayActive'], pr)
            pg2.evaluate("location.hash = '#today'")
            pg2.wait_for_timeout(1500)
            names = pg2.evaluate("()=>Array.from(document.querySelectorAll('button,a')).map(b=>(b.textContent||'').trim())")
            ok('C2 「이미지로 저장」 버튼 이름 유지',
               any(n.startswith('이미지로 저장') for n in names) or any('이미지로 저장' in n for n in names),
               [n for n in names if '저장' in n][:4])
            pg2.evaluate("location.hash = '#skymap'")
            pg2.wait_for_timeout(2400)
            h1 = pg2.evaluate("()=>{const e=document.querySelector('.skymap-culture');"
                              " return e?Math.round(e.getBoundingClientRect().height):null;}")
            pg2.evaluate("()=>{const b=document.querySelector('.skymap-culture .mini-btn'); if(b) b.click();}")
            pg2.wait_for_timeout(1500)
            h2 = pg2.evaluate("()=>{const e=document.querySelector('.skymap-culture');"
                              " return e?Math.round(e.getBoundingClientRect().height):null;}")
            note = pg2.evaluate("()=>{const e=document.querySelector('.skymap-culture-note');"
                                " return e?Math.round(e.getBoundingClientRect().height):null;}")
            ok('C3 전천 지도 서양↔동양 토글 높이 고정 · 설명 한 줄(19px)',
               h1 is not None and abs(h1 - h2) <= 1 and note == 19,
               {'west': h1, 'east': h2, 'note': note})
            pg2.evaluate("location.hash = '#board'")
            pg2.wait_for_timeout(2200)
            like = pg2.evaluate("""()=>{const b=document.querySelector('[aria-pressed][class*="bd-"], .bd-likes');
              return {found: !!b, cls: b?b.className:'', pressed: b?b.getAttribute('aria-pressed'):null};}""")
            ok('C4 게시판 공감 취소 토글(aria-pressed) 유지', like['found'], like)
            bad_loc = []
            for name in ('regions-kr.js', 'data.js', 'index.html', 'app.js'):
                blob = (ROOT / name).read_text(encoding='utf-8')
                for word in ('세마동', '37.1972', '127.0342'):
                    if word in blob:
                        bad_loc.append(name + ':' + word)
            ok('C5 개인 위치(세마동·좌표)가 소스에 없다', not bad_loc, bad_loc[:4])

            # ------------------------------------------------ D 회귀
            over_bad = {}
            console_bad = {}
            for w, h, mob in ((390, 844, True), (1280, 800, False)):
                page = 'mobile.html' if mob else 'desktop.html'
                ctx3, pg3, errs3 = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg3.wait_for_timeout(2000)
                hide_overlays(pg3)
                for v in VIEWS:
                    pg3.evaluate("location.hash = '#%s'" % v)
                    pg3.wait_for_timeout(900 if v not in ('sites', 'spacearchive', 'news', 'catalog') else 1500)
                    o = pg3.evaluate(OVER)
                    if o['over'] > 0:
                        over_bad['%s/%s' % (w, v)] = o['over']
                if errs3:
                    console_bad[str(w)] = errs3[:3]
                ctx3.close()
            ok('D1 20화면 × 390·1280 가로 넘침 0', not over_bad, over_bad)
            ok('D2 20화면 × 390·1280 콘솔 오류 0', not console_bad, console_bad)
            ok('D3 단일 파일판 — v3.165 · 레드라이트 새 규칙 포함',
               ('PARALLAX ' + LABEL) in _single and 'body.red .nc-img,' in _single
               and '--muted: #d0734c;' in _single, {'label': ('PARALLAX ' + LABEL) in _single})
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()

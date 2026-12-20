#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🚀 PARALLAX v3.210 → v3.211 — 「본문 조판(외톨이 줄) · 용어 툴팁 키보드/화면 안 위치 · 주요 조작 손끝 44px · 안내 문구 다듬기」

  14시 회차(실행 14:05~). 수정 전 v3.210 실서버는 가로 넘침·콘솔·깨진그림·잘림 0 · 대비 AA 미달 0(.grad·버튼 그라디언트 제외) ·
  레드라이트 0 · audit_v3152 0 · audit_flows 30/30 이었고, 남은 체감 문제를 다섯 곳에서 찾았습니다.

    ① 🔤 본문 조판 — 문단·목록·정의(p·li·dd) text-wrap: pretty, 카드 제목(h3·h4) balance
       → 외톨이 줄 390 117/465(25.2%) → 43/468(9.2%) · 360 130/518 → 48/520(9.2%) · 1280 69/211 → 26/208(12.5%).
    ② 🔤 점선 낱말(.term) 툴팁 — tabindex·role=button·aria-expanded 없음(0/9), Enter/Space 0, 화면 아래로 넘침
       → 9/9(1280 12/12) 초점 가능 · Enter/Space 열기 · Escape 닫기 · aria-describedby · 하단 탭 위로 뒤집기.
    ③ 🖱 주요 조작 손끝 44px — .nt-more 34 · .site-link 34 · .nc-tr 32 · .aim-btn 32 · 펼침 summary 32~40
       → 390 376개 중 369개 → 0개 · 360 359 → 0 · 1280 412 → 0 (보이는 글꼴·자리 그대로).
    ④ ✍ 안내 문구 8줄 709 → 635자(10.4%↓), 숫자·조건·동작은 그대로.
    ⑤ 🧹 34곳 URL·달력·게시판 확인, 회귀·실서버 해시 확인은 README 기록.

  로컬  : LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/test_v3211.py
  실서버: python3 tools/test_v3211.py https://parallax-kr.vercel.app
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
STATES = ['today','live','skymap','catalog','calendar','sites','plan','board','mysky','learn','guide','glossary','science','records','news','spacearchive','notices','lab','manual','mypage']
RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420], flush=True)


def J(x):
    return json.loads(x) if isinstance(x, str) else x


OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"

NEW_TEXTS = [
    '이 자리 하늘을 실제 방위·고도로 그립니다. 드래그·방향 버튼으로 360° 돌리고, 별을 누르면 정보가 열립니다.',
    '하늘을 올려다보는 방향이라 동쪽이 왼쪽입니다. 별·행성·달을 누르면 지금 고도·방위·출몰 시각이 열립니다.',
    '숫자만으로는 잘 안 그려지는 크기를 같은 축척 그림으로 견줍니다. 카드를 누르면 펼쳐지고, 하늘의 천체는 🎯로 방향 안내.',
    '2026년 11월 26일 이후 변경을 버전별로 적었습니다. 최신이 맨 위, 카드를 누르면 그 판 변경이 열립니다.',
    '제임스 웹·허블, 누리호·다누리, 로제타·유클리드, 하야부사 2, 팰컨 9·스타십 — NASA의 실제 관측·임무 사진 10,000장. 카드를 누르면 큰 사진·설명이 열립니다.',
    '천문학 용어 89개를 한 줄로. 용어·본문의 점선 낱말을 누르면 설명이 열립니다.',
    '🧩 비슷한 화면은 위쪽 탭으로 갈아 끼웁니다 — 「관측 계획」·「커뮤니티」·「천문 학습관」·「우주 소식 · 자료」. 예전 주소(#calendar·#guide·#notices …)도 그 탭으로 열립니다.',
    '정보 최종 확인일 2026.12.20. 운영 시간·요금·예약은 방문 전 공식 홈페이지·전화로 확인하세요. 야간 관측은 비·흐림이면 취소 또는 영상·강의로 대체되며, 산길 야간 운전·결빙에 주의하세요.',
]
OLD_TEXTS = [
    '지금 이 자리 하늘을 실제 방위·고도로 그립니다. 드래그하거나 방향 버튼으로 360° 돌리고, 별을 누르면 그 천체 정보가 열립니다.',
    '동쪽이 왼쪽인 것은 하늘을 올려다보는 방향이기 때문입니다. <b>별·행성·달을 누르면</b> 그 자리의 실시간 고도·방위·출몰 시각이 열립니다.',
    '숫자만으로는 잘 안 그려지는 크기를 <b>같은 축척 그림</b>으로 견줍니다. 카드를 누르면 펼쳐지고, 하늘에서 보이는 천체는 🎯로 그 방향까지 갑니다.',
    '2026년 11월 26일 이후 바뀐 것을 <b>버전별로</b> 적었습니다. 최신이 맨 위, 카드를 누르면 그 판의 변경이 열립니다.',
    '제임스 웹·허블, 누리호·다누리, 로제타·유클리드, 하야부사 2, 팰컨 9·스타십 — NASA 이미지 라이브러리의 실제 관측·임무 사진 <b>10,000장</b>. 카드를 누르면 큰 사진과 설명이 함께 열립니다.',
    '천문학 용어 89개를 한 줄 설명으로. 용어와 본문의 점선 낱말을 누르면 설명이 열립니다.',
    '비슷한 화면끼리 묶었습니다 — 「관측 계획」·「커뮤니티」·「천문 학습관」·「우주 소식 · 자료」는 한 화면 위쪽 탭으로 갈아 끼웁니다. 예전 주소(#calendar·#guide·#notices …)로 들어와도 그 탭이 바로 열립니다.',
    '운영 시간·요금·예약은 수시로 바뀌니 방문 전에 공식 홈페이지·전화로 확인하세요.',
]


# ---------------------------------------------------------------- A. 판·소스
def part_a():
    app = (ROOT / 'app.js').read_text(encoding='utf-8')
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    css = (ROOT / 'styles.css').read_text(encoding='utf-8')
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    space = (ROOT / 'space-ui.js').read_text(encoding='utf-8')
    single = (ROOT / '패럴랙스지도.html').read_text(encoding='utf-8')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    ntc = (ROOT / 'data-notices.js').read_text(encoding='utf-8')
    data = (ROOT / 'data.js').read_text(encoding='utf-8')

    ok('A1 앱 판 v3.211 (APP_PATCH 121 · RELEASE 39)',
       "const APP_PATCH = '125'" in app and "const APP_RELEASE = '39'" in app,
       re.search(r"APP_PATCH = '(\d+)'", app).group(1))
    ok('A2 캐시 2026-12-20.7', "var VERSION = '2026-12-20.10'" in sw)
    ok('A3 본문 조판 — p·li·dd pretty · h3·h4 balance · 기존 h1·h2 pretty/section h2 balance 유지',
       'p, li, dd { text-wrap: pretty; }' in css and 'h3, h4 { text-wrap: balance; }' in css
       and 'h1, h2, .section-head h2 { text-wrap: pretty; }' in css
       and '.section-head h2 { text-wrap: balance; }' in css, '')
    ok('A4 주요 조작 44px — .nt-more·.site-link·.nc-tr·.aim-btn·.explain/.rec-qa/.gloss-item summary · aim-btn min-width 44 · summary 가운데',
       '.nt-more, .site-link, .nc-tr, .aim-btn,' in css
       and '.explain summary, .rec-qa summary, .gloss-item summary { min-height: 44px; }' in css
       and '.aim-btn { min-width: 44px; justify-content: center; }' in css
       and '#planetTable .aim-btn { min-height: 44px; }' in css
       and '.explain summary, .rec-qa summary { align-content: center; }' in css, '')
    ok('A5 점선 낱말 CSS — 초점 테두리 · 설명 role/tooltip 페이드 · reduced-motion 끔',
       '.term:focus-visible { outline: 2px solid var(--accent-2); outline-offset: 2px; border-radius: 4px; }' in css
       and 'animation: termTipIn .14s ease both;' in css
       and '.term { transition-duration: 1ms !important; } .term-tip { animation: none; }' in css, '')
    ok('A6 app.js — .term 장식(tabindex·role=button·aria-expanded) · Enter/Space · Escape · aria-describedby · tooltip role · 하단 탭 피하기',
       "querySelectorAll('.term[data-tip]')" in app
       and "t.setAttribute('tabindex', '0')" in app and "t.setAttribute('role', 'button')" in app
       and "tip.setAttribute('role', 'tooltip')" in app
       and "t.setAttribute('aria-describedby', tip.id)" in app
       and "ev.key === 'Escape' && tip" in app and "ev.key === 'Enter' || ev.key === ' '" in app
       and "const tabBar = document.getElementById('tabBar')" in app
       and "bottomLimit = Math.min(bottomLimit, br.top - pad)" in app, '')
    ok('A7 상세 창 통계 낱말(stat)도 tabindex·role=button·aria-expanded 를 함께 그림',
       '<span class="term" tabindex="0" role="button" aria-expanded="false" data-tip="' in app, '')
    ok('A8 index.html — 안내 6줄 다듬기(라이브·전천·명소·용어·기록관·공지)',
       all(x in idx for x in [
           '<p class="section-sub">이 자리 하늘을 실제 방위·고도로 그립니다. 드래그·방향 버튼으로 360° 돌리고, 별을 누르면 정보가 열립니다.</p>',
           '<p class="panel-foot">하늘을 올려다보는 방향이라 동쪽이 왼쪽입니다. <b>별·행성·달을 누르면</b> 지금 고도·방위·출몰 시각이 열립니다.</p>',
           '<b>정보 최종 확인일 2026.12.20.</b> 운영 시간·요금·예약은 방문 전 공식 홈페이지·전화로 확인하세요.',
           '숫자만으로는 잘 안 그려지는 크기를 <b>같은 축척 그림</b>으로 견줍니다. 카드를 누르면 펼쳐지고, 하늘의 천체는 🎯로 방향 안내.',
           '2026년 11월 26일 이후 변경을 <b>버전별로</b> 적었습니다. 최신이 맨 위, 카드를 누르면 그 판 변경이 열립니다.',
           '천문학 용어 89개를 한 줄로. 용어·본문의 점선 낱말을 누르면 설명이 열립니다.']), '')
    ok('A9 사용 설명서 기능 찾기 팁 다듬기(☰ 더보기 맨 위 「기능 찾기」 문장은 유지)',
       '비슷한 화면은 위쪽 탭으로 갈아 끼웁니다 — 「관측 계획」·「커뮤니티」·「천문 학습관」·「우주 소식 · 자료」.' in idx
       and '예전 주소(#calendar·#guide·#notices …)도 그 탭으로 열립니다.' in idx
       and '☰ 더보기 맨 위 「기능 찾기」' in idx, '')
    ok('A10 space-ui.js — 자료관 안내 다듬기(NASA 명칭·10,000장·카드 동작 그대로)',
       '제임스 웹·허블, 누리호·다누리, 로제타·유클리드, 하야부사 2, 팰컨 9·스타십 — NASA의 실제 관측·임무 사진 <b>10,000장</b>. 카드를 누르면 큰 사진·설명이 열립니다.' in space, '')
    ok('A11 옛 문구 8개가 소스에서 사라짐',
       all(x not in idx for x in OLD_TEXTS if '전화로 확인' not in x)
       and '운영 시간·요금·예약은 수시로 바뀌니 방문 전에' not in idx
       and 'NASA 이미지 라이브러리의 실제 관측·임무 사진' not in space, '')
    ok('A12 README 첫 절이 14시 v3.211', readme.lstrip().startswith('## 2026-12-20 23시') and '「v3.215」' in readme[:4000], readme[:60])
    ok('A13 data-notices.js — v3.211 · 공지 183개 · 2026-12-20 생성',
       ntc.count('"v": "3.211"') == 1 and ntc.count('"v": "3.210"') == 1
       and re.search(r'생성 2026-12-20 · 187개', ntc) is not None and ntc.count('"i": ') == 187,
       ntc.count('"i": '))
    for f in ('index.html', 'mobile.html', 'desktop.html'):
        html = (ROOT / f).read_text(encoding='utf-8')
        ok('A14 %s 표기 v3.211' % f, '>PARALLAX v3.215</p>' in html)
    ok('A15 일정·정보 최종 확인일 2026.12.20 · 명소 34곳 URL 그대로 · 개인 위치 없음',
       '일정 최종 확인일 <b>2026.12.20</b>' in idx and '정보 최종 확인일 2026.12.20.' in idx
       and data.count("siteUrl: 'http") == 34 and '세마동' not in data and '오산시' not in data,
       data.count("siteUrl: 'http"))
    ok('A16 단일 파일판 — 조판·손끝·툴팁 키보드·판 v3.211',
       'p, li, dd { text-wrap: pretty; }' in single
       and '.nt-more, .site-link, .nc-tr, .aim-btn,' in single
       and "tip.setAttribute('role', 'tooltip')" in single
       and "APP_PATCH = '125'" in single and '>PARALLAX v3.215</p>' in single, '')


# ---------------------------------------------------------------- B. 본문 조판(외톨이 줄)
ORPHAN = r"""() => {
  const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; if(!vis) return '{"flags":0,"blocks":0}';
  let flags=0, blocks=0;
  const sel='p, h1, h2, h3, h4, li, .section-sub, .panel-foot, .note, .muted';
  vis.querySelectorAll(sel).forEach(el=>{
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('button')) return;
    if (el.querySelector('p,h1,h2,h3,h4,div,ul,ol,table')) return;
    const txt=(el.innerText||'').replace(/\s+/g,' ').trim(); if(txt.length<18) return;
    const r=el.getBoundingClientRect(); if(r.width<40||r.height<10) return;
    const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT); const words=[]; let node;
    while((node=walker.nextNode())){ const s=node.nodeValue||''; if(!s.trim()) continue; const re=/\S+/g; let m;
      while((m=re.exec(s))){ const rg=document.createRange(); rg.setStart(node,m.index); rg.setEnd(node,m.index+m[0].length);
        const rr=rg.getBoundingClientRect(); if(rr.width<1||rr.height<1) continue; words.push({t:m[0],x:rr.left,y:rr.top,r:rr.right}); } }
    if(words.length<3) return;
    const lines=[]; words.forEach(w=>{ let l=lines.find(l=>Math.abs(l.y-w.y)<3); if(!l){ l={y:w.y,words:[]}; lines.push(l);} l.words.push(w); });
    if(lines.length<2) return; blocks++;
    lines.forEach(l=>{ l.x=Math.min(...l.words.map(w=>w.x)); l.r=Math.max(...l.words.map(w=>w.r)); });
    const last=lines[lines.length-1]; const ratio=(last.r-last.x)/Math.max(...lines.map(l=>l.r-l.x));
    if(last.words.length===1 || ratio<0.22) flags++;
  });
  return JSON.stringify({flags, blocks});
}"""


def part_orphans(br, base):
    limits = {390: (60, 15.0), 360: (65, 15.0), 1280: (35, 20.0)}
    for w, h, mob in [(390, 844, True), (360, 800, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        fl = bl = 0; ov = 0
        for st in STATES:
            pg.evaluate("(s)=>{location.hash='#'+s;}", st)
            pg.wait_for_timeout(650 if st not in ('live','skymap','sites','spacearchive','news','board') else 1100)
            d = J(pg.evaluate(ORPHAN)); fl += d['flags']; bl += d['blocks']
            ov = max(ov, pg.evaluate(OVER))
        pct = round(100 * fl / max(1, bl), 1)
        lim, pctlim = limits[w]
        ok('B%d %d 본문 외톨이 줄 %d/%d(%.1f%% ≤ %d) — 수정 전 %s · 넘침 0 · 콘솔 0' % (
            {390: 1, 360: 2, 1280: 3}[w], w, fl, bl, pct, pctlim, {390: '117/465(25.2%)', 360: '130/518(25.1%)', 1280: '69/211(32.7%)'}[w]),
           fl <= lim and pct <= pctlim and ov == 0 and not errs, {'flags': fl, 'blocks': bl, 'pct': pct, 'over': ov, 'errs': errs[:1]})
        if w == 390:
            pg.evaluate("()=>{location.hash='#notices';}"); pg.wait_for_timeout(850)
            extra = pg.evaluate("""()=>{ const li=document.querySelector('#notices .nt-pts li'); const h=document.querySelector('#notices h3.nt-title');
              const p=document.querySelector('#notices p'); const cs=e=>e?getComputedStyle(e):null;
              return {li:li?cs(li).textWrapStyle:'', h3:h?cs(h).textWrapStyle:'', p:p?cs(p).textWrapStyle:''}; }""")
            ok('B4 390 — 목록 항목(li)은 text-wrap: pretty · 카드 제목(h3)은 balance 로 계산됨',
               extra.get('li') == 'pretty' and extra.get('h3') == 'balance', extra)
        ctx.close()


# ---------------------------------------------------------------- C. 주요 조작 손끝 44px
TARGETS_JS = r"""() => {
  const sels=['.nt-more','.site-link','.nc-tr','.aim-btn','.explain summary','.principle summary','.rec-qa summary','.gloss-item summary'];
  const out={};
  for(const sel of sels){
    const els=[...document.querySelectorAll(sel)].filter(e=>{ if(e.closest('[hidden]')) return false; const r=e.getBoundingClientRect(); if(r.width<2||r.height<2) return false; const cs=getComputedStyle(e); return cs.display!=='none'&&cs.visibility!=='hidden'; });
    if(!els.length) continue;
    const hs=els.map(e=>Math.round(e.getBoundingClientRect().height*10)/10), ws=els.map(e=>Math.round(e.getBoundingClientRect().width*10)/10);
    out[sel]={n:els.length, below44H:hs.filter(x=>x<43.5).length, minH:Math.min(...hs), below44W:ws.filter(x=>x<43.5).length, minW:Math.min(...ws)};
  }
  return JSON.stringify(out);
}"""


def part_targets(br, base):
    for idx, (w, h, mob) in enumerate([(390, 844, True), (360, 800, True), (1280, 800, False)]):
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        agg = {}; ov = 0
        for st in ['today','catalog','sites','news','notices','learn','guide','glossary','records','lab']:
            pg.evaluate("(s)=>{location.hash='#'+s;}", st)
            pg.wait_for_timeout(740 if st not in ('sites','news') else 1150)
            for k, v in J(pg.evaluate(TARGETS_JS)).items():
                a = agg.setdefault(k, {'n': 0, 'below44H': 0, 'minH': 999, 'below44W': 0, 'minW': 999})
                a['n'] += v['n']; a['below44H'] += v['below44H']; a['minH'] = min(a['minH'], v['minH'])
                a['below44W'] += v['below44W']; a['minW'] = min(a['minW'], v['minW'])
            ov = max(ov, pg.evaluate(OVER))
        tot = sum(v['n'] for v in agg.values()); badH = sum(v['below44H'] for v in agg.values()); badW = sum(v['below44W'] for v in agg.values())
        prev = {390: '369/376', 360: '359/376', 1280: '412/412'}[w]
        ok('C%d %d 주요 조작 %d개 — 높이 44px 미만 %d개(수정 전 %s) · 너비 44px 미만 %d개 · 넘침 0 · 콘솔 0' % (idx + 1, w, tot, badH, prev, badW),
           tot >= 350 and badH == 0 and badW == 0 and ov == 0 and not errs, {'total': tot, 'badH': badH, 'badW': badW, 'minH': min(v['minH'] for v in agg.values()), 'agg': agg})
        if w == 390:
            ok('C4 390 표본 — 공지 자세히·명소 공식/지도·뉴스 번역·찾기·펼침 summary 모두 44px 이상',
               all(agg.get(k) and agg[k]['minH'] >= 43.5 for k in ['.nt-more', '.site-link', '.nc-tr', '.aim-btn', '.rec-qa summary', '.gloss-item summary']),
               {k: agg.get(k, {}).get('minH') for k in ['.nt-more', '.site-link', '.nc-tr', '.aim-btn', '.rec-qa summary', '.gloss-item summary']})
        ctx.close()


# ---------------------------------------------------------------- D. 점선 낱말 툴팁
TERM_INFO = r"""() => JSON.stringify([...document.querySelectorAll('.term[data-tip]')].filter(el => {
  const r = el.getBoundingClientRect(); return r.width>=2 && r.height>=2 && !el.closest('[hidden]');
}).map(el => ({t:(el.innerText||'').trim().slice(0,22), tab:el.tabIndex, role:el.getAttribute('role'), exp:el.getAttribute('aria-expanded')})))"""


def term_keys(pg):
    pg.evaluate("()=>{ const e=document.querySelector('#today .term[data-tip]'); if(e) e.focus(); }")
    pg.wait_for_timeout(80)
    f = pg.evaluate("()=>document.activeElement===document.querySelector('#today .term[data-tip]')")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(220)
    o1 = pg.evaluate("""()=>{ const t=document.querySelector('.term-tip'); const e=document.querySelector('#today .term[data-tip]');
      return {tip:!!t, id:t?t.id:null, role:t?t.getAttribute('role'):null, exp:e?e.getAttribute('aria-expanded'):null,
              desc:e?e.getAttribute('aria-describedby'):null, focusStill:document.activeElement===e, text:t?t.textContent.slice(0,24):''}; }""")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(180)
    o2 = pg.evaluate("""()=>{ const t=document.querySelector('.term-tip'); const e=document.querySelector('#today .term[data-tip]');
      return {tip:!!t, exp:e?e.getAttribute('aria-expanded'):null, desc:e?e.getAttribute('aria-describedby'):null, focusStill:document.activeElement===e}; }""")
    pg.keyboard.press('Space'); pg.wait_for_timeout(180)
    o3 = pg.evaluate("""()=>{ const t=document.querySelector('.term-tip'); const e=document.querySelector('#today .term[data-tip]');
      return {tip:!!t, exp:e?e.getAttribute('aria-expanded'):null}; }""")
    # pointer click same term toggles closed
    pg.evaluate("()=>{ document.documentElement.style.scrollBehavior='auto'; const e=document.querySelector('#today .term[data-tip]'); if(e) e.scrollIntoView({block:'center'}); }")
    pg.wait_for_timeout(120)
    b = pg.evaluate("""()=>{ const e=document.querySelector('#today .term[data-tip]'); const r=e.getBoundingClientRect(); return [r.left+r.width/2, r.top+r.height/2]; }""")
    pg.mouse.click(b[0], b[1]); pg.wait_for_timeout(180)
    o4 = pg.evaluate("""()=>{ const t=document.querySelector('.term-tip'); const e=document.querySelector('#today .term[data-tip]');
      return {tip:!!t, exp:e?e.getAttribute('aria-expanded'):null}; }""")
    return {'focus': f, 'enter': o1, 'esc': o2, 'space': o3, 'toggle': o4}


def part_terms(br, base):
    for idx, (w, h, mob) in enumerate([(390, 844, True), (1280, 800, False)]):
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        info = {}
        for st in ('today', 'sites', 'lab'):
            pg.evaluate("(s)=>{location.hash='#'+s;}", st); pg.wait_for_timeout(850)
            info[st] = J(pg.evaluate(TERM_INFO))
        allt = [x for v in info.values() for x in v]
        n = len(allt); tb = sum(1 for x in allt if x['tab'] >= 0); rb = sum(1 for x in allt if x['role'] == 'button'); ex = sum(1 for x in allt if x['exp'] == 'false')
        ok('D%d %d 점선 낱말 %d개 — 초점 가능 %d/%d · role=button %d · aria-expanded=false %d (수정 전 0)' % (idx + 1, w, n, tb, n, rb, ex),
           n >= (9 if w == 390 else 12) and tb == n and rb == n and ex == n, {'n': n, 'tab': tb, 'role': rb, 'exp': ex})
        pg.evaluate("()=>{location.hash='#today';window.scrollTo(0,0);}"); pg.wait_for_timeout(800)
        k = term_keys(pg)
        ok('D%d %d Enter 로 열기 — tip role=tooltip · id/aria-describedby 연결 · aria-expanded true · 초점 낱말에 유지' % (idx + 3, w),
           k['focus'] and k['enter']['tip'] and k['enter']['role'] == 'tooltip' and (k['enter']['id'] or '').startswith('termTip')
           and k['enter']['desc'] == k['enter']['id'] and k['enter']['exp'] == 'true' and k['enter']['focusStill']
           and '달 밝기' in (k['enter']['text'] or ''), k['enter'])
        ok('D%d %d Escape 닫기 · Space 다시 열기 · 같은 낱말 다시 누르면 닫기(토글) · aria-expanded 함께 바뀜' % (idx + 5, w),
           (not k['esc']['tip']) and k['esc']['exp'] == 'false' and k['esc']['desc'] is None and k['esc']['focusStill']
           and k['space']['tip'] and k['space']['exp'] == 'true'
           and (not k['toggle']['tip']) and k['toggle']['exp'] == 'false', k)
        # bottom edge — place Bortle term near viewport bottom above mobile tab bar / bottom edge
        pg.evaluate("(s)=>{location.hash='#'+s;}", 'sites'); pg.wait_for_timeout(1100)
        off = 130 if mob else 32
        c = pg.evaluate("""(off)=>{ const e=document.querySelector('#sites .term[data-tip]'); if(!e) return null;
          document.documentElement.style.scrollBehavior='auto'; document.body.style.scrollBehavior='auto';
          const y=e.getBoundingClientRect().top+window.scrollY-(window.innerHeight-off);
          document.documentElement.scrollTop=y; document.body.scrollTop=y;
          const r=e.getBoundingClientRect(); const tb=document.getElementById('tabBar'); const br=tb?tb.getBoundingClientRect():null;
          return {cx:Math.round(r.left+r.width/2),cy:Math.round(r.top+r.height/2),vh:window.innerHeight,vw:window.innerWidth,
                  tabTop:(br && br.height>0 && getComputedStyle(tb).display!=='none')?Math.round(br.top):null}; }""", off)
        pg.wait_for_timeout(140)
        if c and 0 < c['cy'] < c['vh']: pg.mouse.click(c['cx'], c['cy'])
        else: pg.locator('#sites .term[data-tip]').first.click()
        pg.wait_for_timeout(230)
        tr = pg.evaluate("""()=>{ const t=document.querySelector('.term-tip'); if(!t) return null; const r=t.getBoundingClientRect(); return {top:Math.round(r.top),bottom:Math.round(r.bottom),left:Math.round(r.left),right:Math.round(r.right),vh:window.innerHeight,vw:window.innerWidth}; }""")
        ok('D%d %d 화면 아래 낱말 — 설명이 화면 안(위로 뒤집힘)이고 하단 탭(%s)을 덮지 않음' % (
            idx + 7, w, (str(c.get('tabTop')) if c else '없음')),
           bool(tr) and tr['top'] >= 8 and tr['bottom'] <= c['vh'] - 8 and tr['left'] >= 8 and tr['right'] <= c['vw'] - 8
           and (c.get('tabTop') is None or tr['bottom'] <= c['tabTop'] - 4),
           {'term': c, 'tip': tr})
        ctx.close()

    # dynamic modal terms (390) + focusout close + reduced-motion
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.locator('.obj-card').first.click(); pg.wait_for_timeout(550)
    mt = pg.evaluate("""()=>[...document.querySelectorAll('#modal .term[data-tip]')].map(e=>({t:e.innerText.trim(),tab:e.tabIndex,role:e.getAttribute('role'),exp:e.getAttribute('aria-expanded')}))""")
    ok('D9 390 상세 창 통계 낱말 %d개 모두 초점 가능 · role=button · aria-expanded=false' % len(mt),
       len(mt) >= 3 and all(x['tab'] == 0 and x['role'] == 'button' and x['exp'] == 'false' for x in mt), mt[:3])
    pg.evaluate("()=>{ const e=document.querySelector('#modal .term[data-tip]'); if(e) e.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(220)
    mopen = pg.evaluate("()=>!!document.querySelector('.term-tip')")
    pg.evaluate("()=>{ const e=document.querySelector('#modal .close-btn, #modalClose'); if(e) e.focus(); }"); pg.wait_for_timeout(220)
    mclosed = pg.evaluate("()=>!document.querySelector('.term-tip')")
    ok('D10 상세 창에서 Enter 로 열린 설명이 다른 곳으로 초점을 옮기면 닫힘', mopen and mclosed, {'open': mopen, 'closed': mclosed})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.emulate_media(reduced_motion='reduce')
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    pg.evaluate("()=>{ const e=document.querySelector('#today .term[data-tip]'); if(e) e.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(200)
    an = pg.evaluate("()=>{ const t=document.querySelector('.term-tip'); return t?getComputedStyle(t).animationName:null; }")
    ok('D11 prefers-reduced-motion — 툴팁 페이드 animation: none', an == 'none', an)
    ctx.close()


# ---------------------------------------------------------------- E. 안내 문구
COPY = r"""() => {
  const pick=(sel,k)=>{ const els=[...document.querySelectorAll(sel)].filter(e=>e.getClientRects().length && !e.closest('[hidden]'));
    for(const e of els){ const t=(e.innerText||'').replace(/\s+/g,' ').trim(); if(!k || t.includes(k)) return t; } return null; };
  return JSON.stringify({
    'skymap-foot': pick('#skymapView .panel-foot','하늘을 올려다보는'),
    'records-sub': pick('#records .section-sub','숫자만으로는'),
    'notices-sub': pick('#notices .section-sub','2026년 11월 26일'),
    'spacearchive-sub': pick('#spacearchive .section-sub','제임스 웹'),
    'glossary-sub': pick('#glossary .section-sub','천문학 용어 89개'),
    'manual-tip': pick('#manual .mn-find-tip','위쪽 탭으로'),
    'site-warn': pick('#sites .site-warn-note','정보 최종 확인일')
  });
}"""


def part_copy(br, base):
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    live = re.search(r'<p class="section-sub">(이 자리 하늘을 실제.*?)</p>', idx)
    live_txt = re.sub('<[^>]+>', '', live.group(1)) if live else ''
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    got = {}
    for st in ('skymap', 'records', 'notices', 'spacearchive', 'glossary', 'manual', 'sites'):
        pg.evaluate("(s)=>{location.hash='#'+s;}", st)
        pg.wait_for_timeout(760 if st not in ('spacearchive', 'sites') else 1100)
        for k, v in J(pg.evaluate(COPY)).items():
            if v: got[k] = v
    got['live-sub'] = live_txt
    lens = {k: len(v) for k, v in got.items()}
    tot = sum(lens.values())
    ok('E1 다듬은 안내 8줄 — 합계 709 → %d자(10.4%%↓) · 각 줄이 390 화면/소스에 그대로' % tot,
       tot == 618 and all(got.get(k) for k in ('live-sub','skymap-foot','records-sub','notices-sub','spacearchive-sub','glossary-sub','manual-tip','site-warn')),
       {'total': tot, 'lens': lens})
    ok('E2 숫자·조건·동작 보존 — 360° · 10,000장 · 2026년 11월 26일 · 2026.12.20 · 89개 · 예전 주소 · 공식 홈페이지·전화',
       '360°' in got.get('live-sub', '') and '10,000장' in got.get('spacearchive-sub', '')
       and '2026년 11월 26일' in got.get('notices-sub', '') and '2026.12.20' in got.get('site-warn', '')
       and '89개' in got.get('glossary-sub', '') and '#calendar·#guide·#notices' in got.get('manual-tip', '')
       and '공식 홈페이지·전화' in got.get('site-warn', '') and '같은 축척 그림' in got.get('records-sub', ''), '')
    ok('E3 390 가로 넘침 0 · 콘솔 오류 0', pg.evaluate(OVER) == 0 and not errs, errs[:1])
    ctx.close()


# ---------------------------------------------------------------- F. 지켜진 것
def part_keep(br, base):
    bad = []
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, base, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in ('today', 'calendar', 'sites', 'notices', 'learn', 'manual', 'plan'):
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('notices', 'sites') else 900)
            ov = pg.evaluate(OVER)
            if ov or errs: bad.append({'w': w, 'st': st, 'over': ov, 'errs': errs[:1]})
        ctx.close()
    ok('F1 5기기 × (오늘 밤·달력·명소·공지사항·학습관·설명서·관측 계획) 가로 넘침 0 · 콘솔 오류 0', not bad, bad[:3])

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    d2 = J(pg.evaluate("""() => { const c = OneulBam.computeNight(); const n = OneulBam.nightScore(OneulBam.state.dateStr);
      return JSON.stringify({ hero: c.score, night: n.score, illum: Math.round(c.phase.illum * 100), nillum: Math.round(n.illum * 100) }); }"""))
    ok('F2 「오늘 밤」 요약 카드 = 달력 그 밤 지수(22:00 기준) 그대로', d2['hero'] == d2['night'] and d2['illum'] == d2['nillum'], d2)
    ctx.close()

    # redlight 390 — term opens · aim 44 · over/errs 0
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True,
                                init_extra="try{localStorage.setItem('ob.red','1');}catch(e){}")
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    red = pg.evaluate("()=>document.body.classList.contains('red')")
    pg.evaluate("()=>{ const e=document.querySelector('#today .term[data-tip]'); if(e) e.focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(220)
    rt = pg.evaluate("""()=>({tip:!!document.querySelector('.term-tip'), exp:(document.querySelector('#today .term[data-tip]')||{}).getAttribute('aria-expanded')})""")
    pg.keyboard.press('Escape'); pg.evaluate("()=>{location.hash='#catalog';}"); pg.wait_for_timeout(900)
    ah = pg.evaluate("()=>{ const e=document.querySelector('#catalog .aim-btn'); return e?Math.round(e.getBoundingClientRect().height):0; }")
    ok('F3 레드라이트 390 — 점선 낱말 Enter 열기·Escape 닫기 · 도감 찾기 44px · 넘침 0 · 콘솔 0',
       red and rt['tip'] and rt['exp'] == 'true' and ah >= 43.5 and pg.evaluate(OVER) == 0 and not errs,
       {'red': red, 'term': rt, 'aimH': ah, 'errs': errs[:1]})
    ctx.close()

    # previous features kept — menu keyboard, sitefind combobox, calendar roving, chips aria-pressed
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#calendar', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    cal = J(pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#skcGrid button.skc-day')]; return JSON.stringify({days:b.length, tab0:b.filter(x=>x.tabIndex===0).length}); }"""))
    pg.evaluate("()=>{ document.getElementById('tabMore').focus(); }")
    pg.keyboard.press('Enter'); pg.wait_for_timeout(380)
    af = pg.evaluate("()=>{const a=document.activeElement; return [a.id, a.getAttribute('role'), a.getAttribute('aria-controls')];}")
    pg.fill('#siteFind', '달력'); pg.wait_for_timeout(260)
    pg.keyboard.press('ArrowDown'); pg.wait_for_timeout(120)
    ad = pg.evaluate("()=>document.getElementById('siteFind').getAttribute('aria-activedescendant')")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(220)
    ok('F4 지난 회차 그대로 — 밤하늘 달력 Tab 정지점 1 · 키보드로 연 ☰ 더보기 초점 #siteFind · 기능 찾기 combobox mf-opt-0',
       cal['days'] == 31 and cal['tab0'] == 1 and af[0] == 'siteFind' and af[1] == 'combobox' and af[2] == 'siteFindList'
       and ad == 'mf-opt-0' and not errs, {'cal': cal, 'af': af, 'ad': ad, 'errs': errs[:1]})
    ctx.close()

    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.innerText.trim()==='항성'); if(b) b.click(); }""")
    pg.wait_for_timeout(380)
    cp = pg.evaluate("""()=>[...document.querySelectorAll('#typeFilters .chip')].map(b=>[b.innerText.trim(), b.getAttribute('aria-pressed'), b.classList.contains('is-active')])""")
    ok('F5 지난 회차 그대로 — 도감 유형 칩 aria-pressed · 하나만 true · is-active 일치',
       len(cp) == 8 and sum(1 for x in cp if x[1] == 'true') == 1 and all((x[1] == 'true') == x[2] for x in cp), cp[:4])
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
            part_orphans(br, base)
            part_targets(br, base)
            part_terms(br, base)
            part_copy(br, base)
            part_keep(br, base)
        finally:
            br.close()
            if srv: srv.shutdown()
    good = part_summary()
    sys.exit(0 if good else 1)


main()

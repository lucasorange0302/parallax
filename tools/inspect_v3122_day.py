#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🔭 v3.122 낮 12시 자율 점검 — 통합 도감 실제 조작 흐름 + 곁가지 기능 (2026-12-10)

  LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \
  python3 tools/inspect_v3122_day.py https://parallax-kr.vercel.app

  기존 검사(test_v3122)가 보지 않는 「사람이 실제로 누르는 순서」를 훑습니다.
    · 390·360·1280 에서 페이지 넘김 1→2→3→1, 정렬 바꾸면 1쪽, 검색→지우기, 0건 문구,
      별자리 드롭다운, 지평선 위 필터, 필터 초기화, 카드 상세 열고 ‹ › 넘기기
    · 별자리 그림 · 실험실 3종 · 구름 차트 · 사진첩 · 지역 선택
"""
import json
import os
import re
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
RES = []
OUT = '/workspace/screenshots/day1210'
os.makedirs(OUT, exist_ok=True)


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:420])


JS_NAMES = "(() => [...document.querySelectorAll('#catalogGrid .obj-card .obj-name')].map(e=>e.textContent.trim()))()"
JS_COUNT = "(() => (document.querySelector('#catalogCount')||{}).textContent)()"
JS_PAGE = "(() => (document.querySelector('#ucPage')||{}).textContent)()"
JS_OVER = "(() => ({ov: document.documentElement.scrollWidth - document.documentElement.clientWidth, sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth}))()"


def catalog_flow(br, vp, mobile):
    W = vp[0]
    tag = 'ph%d' % W
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mobile else 'desktop.html', '#catalog',
                                viewport=vp, mobile=mobile)
    pg.wait_for_timeout(3000)

    st = json.loads(pg.evaluate('JSON.stringify(OneulBam.ucStats())'))
    cnt = pg.evaluate(JS_COUNT) or ''
    badge = pg.evaluate("(() => {const b=document.querySelector('#c2total'); return b?b.textContent:''})()")
    page = pg.evaluate(JS_PAGE)
    per = 24 if W < 700 else 60
    ok('[%s] 통합 목록 총수 · 배지 · 쪽수' % tag,
       st['total'] >= 135000 and badge.startswith('전체 135,7') and per == len(pg.evaluate(JS_NAMES))
       and page == '1 / ' + '{:,}'.format((st['total'] + per - 1) // per),
       {'stats': st, 'badge': badge, 'page': page, 'cards': len(pg.evaluate(JS_NAMES))})
    ok('[%s] 표시 범위 문구 1–%d' % (tag, per), ('1–%d' % per) in cnt, cnt)

    p1 = pg.evaluate(JS_NAMES)
    pg.click('#ucNext')
    pg.wait_for_timeout(900)
    p2 = pg.evaluate(JS_NAMES)
    page2 = pg.evaluate(JS_PAGE)
    dup12 = set(p1) & set(p2)
    ok('[%s] 다음 쪽 → 2쪽 · 카드 겹침 0' % tag, page2.startswith('2 / ') and len(p2) == per and not dup12,
       {'page': page2, 'dup': sorted(dup12)[:5], 'head': p2[:3]})
    pg.click('#ucNext')
    pg.wait_for_timeout(900)
    p3 = pg.evaluate(JS_NAMES)
    ok('[%s] 3쪽 · 1·2쪽과 겹침 0' % tag,
       pg.evaluate(JS_PAGE).startswith('3 / ') and not (set(p3) & set(p1)) and not (set(p3) & set(p2)),
       {'page': pg.evaluate(JS_PAGE), 'head': p3[:2]})
    ok('[%s] 1쪽에서 ← 이전 비활성' % tag, pg.evaluate("document.querySelector('#ucPrev').disabled") is False)
    pg.click('#ucPrev'); pg.wait_for_timeout(700)
    pg.click('#ucPrev'); pg.wait_for_timeout(900)
    back = pg.evaluate(JS_NAMES)
    ok('[%s] 이전 두 번 → 1쪽 같은 카드' % tag, pg.evaluate(JS_PAGE).startswith('1 / ') and back == p1,
       {'page': pg.evaluate(JS_PAGE), 'same': back == p1})
    ok('[%s] 1쪽에서 ← 이전 비활성' % tag, pg.evaluate("document.querySelector('#ucPrev').disabled") is True)

    # 정렬 바꾸면 첫 쪽으로
    pg.click('#ucNext'); pg.wait_for_timeout(800)
    pg.select_option('#sortSelect', 'mag')
    pg.wait_for_timeout(1500)
    mag_first = pg.evaluate(JS_NAMES)
    ok('[%s] 정렬 「밝은 순」 → 1쪽부터 · 문구 갱신' % tag,
       pg.evaluate(JS_PAGE).startswith('1 / ') and '밝은 순' in (pg.evaluate(JS_COUNT) or '') and mag_first != p1,
       {'page': pg.evaluate(JS_PAGE), 'head': mag_first[:3], 'cnt': (pg.evaluate(JS_COUNT) or '')[-30:]})
    mags = pg.evaluate("""(() => [...document.querySelectorAll('#catalogGrid .obj-card .obj-meta span')]
        .map(e=>e.textContent).filter(t=>t.startsWith('등급'))
        .map(t=>parseFloat(t.replace('등급','').replace('+','').trim())).filter(v=>!isNaN(v)))()""")
    ok('[%s] 밝은 순 정렬 실제 오름차순' % tag, mags == sorted(mags) and len(mags) > per // 2, mags[:6])

    # 검색 → 지우기
    pg.fill('#searchInput', '메시에')
    pg.wait_for_timeout(1600)
    c_cnt = pg.evaluate(JS_COUNT) or ''
    ok('[%s] 「메시에」→ 110개 · 별자리 0' % tag,
       '천체 110개' in c_cnt and '별자리 0' in c_cnt and len(pg.evaluate(JS_NAMES)) == per, c_cnt)
    ok('[%s] 검색 중 지우기 버튼 보임' % tag, pg.evaluate("document.querySelector('#searchClear').hidden") is False)
    pg.click('#searchClear')
    pg.wait_for_timeout(1400)
    ok('[%s] 지우기 → 전체 목록 복귀 · 검색어 비움' % tag,
       pg.evaluate("document.querySelector('#searchInput').value") == '' and '전체' in (pg.evaluate(JS_COUNT) or '')
       and pg.evaluate("document.querySelector('#searchClear').hidden") is True, pg.evaluate(JS_COUNT))

    # 0건
    pg.fill('#searchInput', 'ㅁㄴㅇㄹㅋㅌ')
    pg.wait_for_timeout(1500)
    empty = pg.evaluate("(() => {const g=document.querySelector('#catalogGrid'); return g?g.textContent.trim():''})()")
    ok('[%s] 없는 검색어 → 0건 안내 문구' % tag, '조건에 맞는 천체가 없습니다' in empty, empty[:60])
    ok('[%s] 0건일 때 페이지 넘김 숨김' % tag, pg.evaluate("document.querySelector('#ucPager').hidden") is True,
       {'hidden': pg.evaluate("document.querySelector('#ucPager').hidden"),
        'page': pg.evaluate("document.querySelector('#ucPage').textContent")})
    pg.click('#searchClear'); pg.wait_for_timeout(1200)

    # 별자리 드롭다운
    ncon = pg.evaluate("document.querySelectorAll('#conSelect option').length")
    pg.select_option('#conSelect', 'Ori')
    pg.wait_for_timeout(1500)
    ocon = pg.evaluate(JS_COUNT) or ''
    cards_con = pg.evaluate("""(() => [...document.querySelectorAll('#catalogGrid .obj-card')]
        .map(e=>e.textContent).filter(t=>t.includes('오리온')).length)()""")
    ok('[%s] 별자리 드롭다운 89개(모든+88)' % tag, ncon == 89, ncon)
    ok('[%s] 오리온자리 거르기 — 조건 문구 · 카드가 오리온' % tag,
       '조건에 맞는' in ocon and cards_con >= per - 3, {'cnt': ocon, 'cards': cards_con,
                                                       'head': pg.evaluate(JS_NAMES)[:3]})

    # 지평선 위 필터
    pg.click('#filterReset'); pg.wait_for_timeout(1300)
    pg.check('#onlyVisible')
    pg.wait_for_timeout(1600)
    vis_cnt = pg.evaluate(JS_COUNT) or ''
    ok('[%s] 지평선 위 필터 — 조건 문구 · 0보다 큼' % tag,
       '조건에 맞는' in vis_cnt and not vis_cnt.startswith('조건에 맞는 <b>0'), vis_cnt)
    pg.click('#filterReset'); pg.wait_for_timeout(1300)
    ok('[%s] 필터 초기화 — 전체 복귀 · 정렬 메시에 우선' % tag,
       pg.evaluate("document.querySelector('#onlyVisible').checked") is False
       and pg.evaluate("document.querySelector('#conSelect').value") == ''
       and '메시에 우선' in (pg.evaluate(JS_COUNT) or ''), pg.evaluate(JS_COUNT))

    # 상세 창 · ‹ › 넘기기
    pg.click('#catalogGrid .obj-card')
    pg.wait_for_timeout(900)
    t1 = pg.evaluate("(() => (document.querySelector('#modalTitle')||{}).textContent)()")
    img1 = pg.evaluate("(() => {const i=document.querySelector('#modalBody img'); return i?i.src:''})()")
    pg.evaluate("""(() => {const b=[...document.querySelectorAll('#modalBody button')]
        .find(x=>x.textContent.trim()==='›'); if (b) b.click();})()""")
    pg.wait_for_timeout(1200)
    img2 = pg.evaluate("(() => {const i=document.querySelector('#modalBody img'); return i?i.src:''})()")
    ok('[%s] 카드 상세 열림 · 사진 ‹ › 넘김' % tag, bool(t1) and bool(img1) and img1 != img2,
       {'title': t1, 'a': img1[-60:], 'b': img2[-60:]})
    pg.keyboard.press('Escape'); pg.wait_for_timeout(500)

    over = pg.evaluate(JS_OVER)
    ok('[%s] 가로 넘침 0' % tag, over['ov'] == 0, over)
    ok('[%s] 콘솔 오류 0' % tag, errs == [], errs[:3])
    pg.screenshot(path=OUT + '/%s-catalog-p3.png' % tag)
    ctx.close()


def extras(br):
    # 별자리 그림
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#live')
    pg.evaluate("try{localStorage.setItem('bw.live.conArt','1')}catch(e){}")
    pg.reload(wait_until='networkidle'); pg.wait_for_timeout(2600)
    drew = 0
    for _ in range(14):
        drew = pg.evaluate('(OneulBam.live.artDrawn||0)')
        if drew: break
        pg.wait_for_timeout(500)
    ok('[390] 별자리 그림 실제로 그려짐', drew > 0, drew)
    pg.click('#liveArtChip'); pg.wait_for_timeout(700)
    off = pg.evaluate('(OneulBam.live.artDrawn||0)')
    ok('[390] 그림 OFF → 0장', off == 0, off)
    pg.click('#liveArtChip'); pg.wait_for_timeout(900)

    # 구름 차트
    chart = pg.evaluate("""(() => {const c=document.querySelector('#cloudChart');
        return c ? {n:c.children.length, txt:c.textContent.slice(0,120),
                    empty:c.classList.contains('cc-empty'), skel:c.classList.contains('cc-skel')} : null})()""")
    ok('[390] 구름 차트 칸 그려짐(기상 예보 있음)', bool(chart) and chart['n'] > 0 and not chart['skel'],
       chart)
    ok('[390] 라이브 콘솔 오류 0', errs == [], errs[:3])
    ctx.close()

    # 실험실 3종
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#learn')
    pg.evaluate("document.querySelector('[data-learn-tab=\"lab\"]')?.click()")
    pg.wait_for_timeout(1000)
    labs = pg.evaluate("document.querySelectorAll('[data-lsim]').length")
    ok('[390] 실험실 3종', labs == 3, labs)
    pg.evaluate("document.querySelector('[data-lsim=\"mass\"] [data-act=\"play\"]').click()")
    pg.wait_for_timeout(300)
    lbl = pg.evaluate("document.querySelector('[data-lsim=\"mass\"] [data-act=\"play\"]').textContent")
    ok('[390] 별의 일생 재생 → 멈춤 버튼', '멈춤' in lbl, lbl)
    fit = json.loads(pg.evaluate("""JSON.stringify((()=>{const cv=document.querySelector('[data-lsim="kepler"] canvas');
        const W=cv.parentNode.clientWidth,H=parseInt(cv.style.height);
        return {a:LabSims.keplerFit(0.8,W,H),b:LabSims.keplerFit(0,W,H),W:W,H:H};})())"""))
    a = fit['a']
    ok('[390] 케플러 e=0.8 궤도가 캔버스 안', a['minX'] >= 0 and a['maxX'] <= fit['W']
       and a['minY'] >= 0 and a['maxY'] <= fit['H'], a)
    pg.evaluate("document.querySelector('[data-lsim=\"redshift\"] [data-act=\"play\"]').click()")
    pg.wait_for_timeout(200)
    z1 = pg.evaluate("document.querySelector('[data-lsim=\"redshift\"] .sim-readout').textContent")
    pg.wait_for_timeout(1500)
    z2 = pg.evaluate("document.querySelector('[data-lsim=\"redshift\"] .sim-readout').textContent")
    ok('[390] 적색편이 재생이 움직임', z1 != z2, [z1[:40], z2[:40]])
    ok('[390] 학습관 콘솔 오류 0', errs == [], errs[:3])
    ctx.close()

    # 사진첩 · 기록관
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#mysky')
    pg.wait_for_timeout(2000)
    for _ in range(7):
        pg.mouse.wheel(0, 700); pg.wait_for_timeout(350)
    pg.wait_for_timeout(1200)
    imgs = pg.evaluate("""(() => [...document.querySelectorAll('#mysky img')]
        .map(i=>({s:i.currentSrc||i.src, w:i.naturalWidth})))()""")
    bad = [i for i in imgs if not i['w']]
    ok('[390] 내가 찍은 하늘 사진 모두 로드', len(imgs) >= 4 and not bad, {'n': len(imgs), 'bad': bad[:2]})
    ok('[390] 사진첩 콘솔 오류 0', errs == [], errs[:3])
    ctx.close()


def main():
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        catalog_flow(br, (390, 844), True)
        catalog_flow(br, (360, 800), True)
        catalog_flow(br, (1280, 800), False)
        extras(br)
        br.close()
    bad = [r for r in RES if not r['ok']]
    print('\n==== %d/%d 통과 ====' % (len(RES) - len(bad), len(RES)))
    if bad:
        print('FAIL: ' + ', '.join(r['name'] for r in bad))


if __name__ == '__main__':
    main()

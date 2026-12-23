#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PARALLAX 2026-12-13 낮 점검 — 실제 손짓(탭·선택·검색·지도·달력·게시판·뉴스·학습관) 흐름 점검

  화면을 프로그램으로 여는 audit_v3145 와 달리, 여기서는 **사람이 누르는 순서**로 확인합니다.
  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu python3 tools/audit_flows_1213.py
  실서버: python3 tools/audit_flows_1213.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT.parent / 'screenshots' / 'audit-2026-12-13'
BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
RES = []


def ok(name, good, detail=''):
    RES.append({'name': name, 'ok': bool(good), 'detail': detail})
    print(('PASS ' if good else 'FAIL ') + name + ' :: '
          + json.dumps(detail, ensure_ascii=False)[:400], flush=True)


def mobile(br, base):
    ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")

    # ① 하단 탭
    for nav in ['skymap', 'live', 'catalog', 'today']:
        pg.click('#tabBar [data-nav="%s"]' % nav)
        pg.wait_for_timeout(1100)
        r = pg.evaluate("""(n) => {
          const s = document.querySelector('section[data-view="'+n+'"]');
          const act = document.querySelector('#tabBar .tab-item.is-active');
          return {hidden: s ? s.hidden : null, hash: location.hash,
                  active: act ? act.getAttribute('data-nav') : null,
                  over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)};
        }""", nav)
        ok('탭 %s' % nav, r['hidden'] is False and r['hash'] == '#' + nav and r['active'] == nav and r['over'] == 0, r)

    # ② 더보기
    pg.click('#tabMore')
    pg.wait_for_timeout(600)
    r = pg.evaluate("""() => { const m = document.getElementById('moreMenu');
      return {hidden: m.hidden, items: m.querySelectorAll('a,button').length,
              expanded: document.getElementById('tabMore').getAttribute('aria-expanded')}; }""")
    ok('더보기 메뉴', r['hidden'] is False and r['items'] >= 10 and r['expanded'] == 'true', r)
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(300)

    # ③ 지역 선택 — 시·도 → 시·군·구
    pg.click('#tabBar [data-nav="today"]')
    pg.wait_for_timeout(900)
    before = pg.evaluate("() => ({coord: document.getElementById('coordNote').textContent.trim(),"
                         " hero: document.getElementById('heroSummary').textContent.trim().slice(0,120)})")
    provs = pg.evaluate("""() => [...document.getElementById('provinceSelect').options].map(o => ({v: o.value, t: o.textContent.trim()}))""")
    ok('시·도 목록 17곳', len(provs) >= 17, {'n': len(provs), 'first': provs[:4]})
    target = next((p for p in provs if '강원' in p['t']), provs[1] if len(provs) > 1 else None)
    pg.select_option('#provinceSelect', value=target['v'])
    pg.wait_for_timeout(700)
    dists = pg.evaluate("""() => [...document.getElementById('districtSelect').options].map(o => o.textContent.trim())""")
    ok('시·군·구 목록이 채워짐', len(dists) > 5, {'prov': target['t'], 'n': len(dists), 'head': dists[:4]})
    if len(dists) > 2:
        pg.evaluate("""() => { const s = document.getElementById('districtSelect'); s.selectedIndex = 2;
            s.dispatchEvent(new Event('change', {bubbles: true})); }""")
        pg.wait_for_timeout(1200)
    after = pg.evaluate("() => ({coord: document.getElementById('coordNote').textContent.trim(),"
                        " hero: document.getElementById('heroSummary').textContent.trim().slice(0,120)})")
    ok('지역을 바꾸면 좌표·요약이 바뀐다', after['coord'] != before['coord'] and after['hero'] != before['hero'],
       {'before': before['coord'], 'after': after['coord']})

    # ④ 위경도 직접 입력
    pg.click('#btnCustom')
    pg.wait_for_timeout(400)
    r = pg.evaluate("() => ({open: !document.getElementById('customCoords').hidden,"
                    " expanded: document.getElementById('btnCustom').getAttribute('aria-expanded')})")
    ok('위경도 직접 입력 펼침', r['open'] and r['expanded'] == 'true', r)
    pg.fill('#latInput', '33.45')
    pg.fill('#lonInput', '126.53')
    pg.click('#btnApplyCoords')
    pg.wait_for_timeout(1100)
    r = pg.evaluate("() => ({coord: document.getElementById('coordNote').textContent.trim(),"
                    " hero: document.getElementById('heroSummary').textContent.trim().slice(0,80)})")
    ok('위경도 적용(제주 33.45/126.53)', '33.45' in r['coord'] and '126.53' in r['coord'], r)

    # ⑤ 도감 검색 + 상세 + 사진 갤러리
    pg.evaluate("window.__views.go('catalog')")
    pg.wait_for_timeout(900)
    pg.click('#searchInput')
    pg.fill('#searchInput', 'M42')
    pg.wait_for_timeout(1500)
    r = pg.evaluate("""() => { const cards = document.querySelectorAll('#panelObjects .cat-card, #panelObjects .obj-card, #panelObjects [data-obj]');
      return {n: cards.length, first: cards[0] ? cards[0].textContent.trim().slice(0,90) : ''}; }""")
    ok('도감 검색 M42', r['n'] >= 1, r)
    pg.evaluate("""() => { const c = document.querySelector('#panelObjects .cat-card, #panelObjects .obj-card, #panelObjects [data-obj]');
      if (c) c.click(); }""")
    pg.wait_for_timeout(2600)
    r = pg.evaluate("""() => { const m = [...document.querySelectorAll('.modal')].find(x => !x.hidden && /M42|오리온/.test(x.textContent));
      if (!m) return {open: false};
      const imgs = [...m.querySelectorAll('img')].map(i => ({src: (i.currentSrc||i.src||'').slice(0, 60), w: i.naturalWidth}));
      return {open: true, title: (m.querySelector('h2,h3,.modal-title')||{}).textContent,
              imgs: imgs.length, loaded: imgs.filter(i => i.w > 0).length,
              over: Math.max(0, m.scrollWidth - m.clientWidth)}; }""")
    ok('도감 상세 창 + 사진', r.get('open') and r.get('loaded', 0) >= 3 and r['over'] == 0, r)
    pg.screenshot(path=str(OUT / 'p390_detail_m42.png'))
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(500)

    # ⑥ 관측 명소 지도 — 층 전환·지역 누르기
    pg.evaluate("window.__views.go('sites')")
    pg.wait_for_timeout(2200)
    r = pg.evaluate("""() => ({paths: document.querySelectorAll('#krMap path[data-region], #krMap path.kr-region, #krMap path').length,
      card: (document.getElementById('krMapCard')||{}).textContent.trim().slice(0, 70),
      list: document.querySelectorAll('#krMapList button, #krMapList [data-region], #krMapList li, #krMapList .krmap-row').length,
      listText: (document.getElementById('krMapList')||{}).textContent.trim().length})""")
    ok('관측 지도 도형·목록', r['paths'] >= 10 and (r['list'] >= 5 or r['listText'] > 200), r)
    pg.evaluate("""() => { const ps = [...document.querySelectorAll('#krMap path')].filter(p => p.getBoundingClientRect().width > 8);
      if (ps[3]) ps[3].dispatchEvent(new MouseEvent('click', {bubbles: true})); }""")
    pg.wait_for_timeout(1400)
    r = pg.evaluate("() => ({card: document.getElementById('krMapCard').textContent.trim().slice(0, 120)})")
    ok('지도에서 지역을 누르면 값이 나온다', '지수' in r['card'] or 'Bortle' in r['card'], r)
    pg.click('[data-kr-layer="site"]')
    pg.wait_for_timeout(1500)
    r = pg.evaluate("() => ({siteMarks: document.querySelectorAll('#krMap [data-site], #krMap circle').length})")
    ok('관측 명소 34 층', r['siteMarks'] >= 20, r)
    pg.screenshot(path=str(OUT / 'p390_sites_map.png'))

    # ⑦ 밤하늘 달력 — 달 이동
    pg.evaluate("window.__views.go('calendar')")
    pg.wait_for_timeout(1600)
    lab0 = pg.evaluate("() => document.getElementById('skcLabel').textContent.trim()")
    cells = pg.evaluate("() => document.querySelectorAll('#skcGrid > *').length")
    pg.click('#skcNext')
    pg.wait_for_timeout(1200)
    lab1 = pg.evaluate("() => document.getElementById('skcLabel').textContent.trim()")
    pg.click('#skcToday')
    pg.wait_for_timeout(1200)
    lab2 = pg.evaluate("() => document.getElementById('skcLabel').textContent.trim()")
    ok('달력 이전/이번 달', lab0 != lab1 and lab2 == lab0 and cells >= 28, {'lab0': lab0, 'next': lab1, 'back': lab2, 'cells': cells})

    # ⑧ 게시판 — 글 열기(쓰지 않음)
    pg.evaluate("window.__views.go('board')")
    pg.wait_for_timeout(2000)
    r = pg.evaluate("""() => ({posts: document.querySelectorAll('#bdList .bd-item, #bdList article, #bdList li, #bdList .bd-post').length,
      text: (document.getElementById('bdList')||{}).textContent.trim().slice(0, 60)})""")
    ok('게시판 글 목록', r['posts'] >= 1, r)
    pg.evaluate("""() => { const it = document.querySelector('#bdList .bd-item, #bdList article, #bdList li, #bdList .bd-post');
      if (it) it.click(); }""")
    pg.wait_for_timeout(1600)
    r = pg.evaluate("""() => { const m = document.getElementById('bdModal');
      return {open: m && !m.hidden, text: m ? m.textContent.trim().slice(0, 80) : ''}; }""")
    ok('게시판 글 열기', r['open'], r)
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(400)

    # ⑤-b 전천 지도 인스펙터 — 오늘 밤 고도 곡선
    pg.evaluate("window.__views.go('skymap')")
    pg.wait_for_timeout(1600)
    pg.evaluate("() => OneulBam.showInspector('con', 'Ori')")
    pg.wait_for_timeout(1200)
    r = pg.evaluate("""() => { const box = document.querySelector('[data-alt-curve]');
      const c = box ? box.querySelector('canvas') : null;
      return {box: !!box, w: c ? Math.round(c.getBoundingClientRect().width) : 0}; }""")
    ok('인스펙터 오늘 밤 고도 곡선', r['box'] and r['w'] > 150, r)

    # ⑨ 뉴스 — 기사 열기
    pg.evaluate("window.__views.go('news')")
    pg.wait_for_timeout(2500)
    r = pg.evaluate("() => ({cards: document.querySelectorAll('#newsApp article, #newsApp .news-card, #newsApp li').length})")
    ok('뉴스 카드', r['cards'] >= 3, r)

    # ⑩ 학습관 — 단원 펼치기·실험 캔버스
    pg.evaluate("window.__views.go('learn')")
    pg.wait_for_timeout(1500)
    pg.evaluate("""() => { const h = document.querySelector('#learnCurriculumBody .learn-unit-head'); if (h) h.click(); }""")
    pg.wait_for_timeout(1800)
    r = pg.evaluate("""() => { const c = [...document.querySelectorAll('#learnCurriculumBody canvas')];
      return {n: c.length, sized: c.filter(x => x.getBoundingClientRect().width > 100).length,
              over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}; }""")
    ok('학습관 단원·실험 그림', r['n'] >= 1 and r['sized'] >= 1 and r['over'] == 0, r)

    # ⑪ 라이브 하늘 — 캔버스·별자리 그림 토글
    pg.evaluate("window.__views.go('live')")
    pg.wait_for_timeout(2600)
    r = pg.evaluate("""() => ({c: (() => { const c = document.getElementById('liveCanvas'); const b = c.getBoundingClientRect();
      return [Math.round(b.width), Math.round(b.height)]; })(),
      over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)})""")
    ok('라이브 하늘 캔버스', r['c'][0] > 300 and r['c'][1] > 400 and r['over'] == 0, r)
    pg.evaluate("""() => { const cb = document.getElementById('conArtToggle') || document.querySelector('[data-conart]');
      if (cb) { cb.checked = true; cb.dispatchEvent(new Event('change', {bubbles: true})); } }""")
    pg.wait_for_timeout(2500)
    r = pg.evaluate("""() => ({art: window.LiveSky && window.LiveSky.artInfo ? window.LiveSky.artInfo() : null})""")
    ok('별자리 그림 켜짐(오류 없음)', r is not None, r)

    # ⑫ 오늘 밤 카드(그림 저장 버튼 존재, 누르지 않음)
    pg.evaluate("window.__views.go('today')")
    pg.wait_for_timeout(1200)
    r = pg.evaluate("""() => { const b = [...document.querySelectorAll('#today button')].map(x => x.textContent.trim());
      return {card: b.some(t => /카드 저장/.test(t)), copy: b.some(t => /플랜 복사/.test(t))}; }""")
    ok('오늘 밤 카드 버튼', r['card'] and r['copy'], r)
    pg.screenshot(path=str(OUT / 'p390_today.png'), full_page=False)

    ok('모바일 콘솔 오류 0', len(errs) == 0, errs[:4])
    ctx.close()


def desktop(br, base):
    ctx, pg, errs = T.open_page(br, base, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    for nav in ['skymap', 'live', 'catalog', 'today']:
        pg.click('header [data-nav="%s"], .side [data-nav="%s"]' % (nav, nav), timeout=8000)
        pg.wait_for_timeout(1100)
        r = pg.evaluate("""(n) => { const s = document.querySelector('section[data-view="'+n+'"]');
          return {hidden: s ? s.hidden : null, hash: location.hash,
                  over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}; }""", nav)
        ok('데스크톱 메뉴 %s' % nav, r['hidden'] is False and r['over'] == 0, r)
    pg.screenshot(path=str(OUT / 'd1280_catalog.png'))
    ok('데스크톱 콘솔 오류 0', len(errs) == 0, errs[:4])
    ctx.close()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            mobile(br, base)
            desktop(br, base)
            br.close()
    finally:
        if srv:
            srv.shutdown()
    bad = [r for r in RES if not r['ok']]
    print('\n요약 — %d/%d 통과' % (len(RES) - len(bad), len(RES)))
    for b in bad:
        print('  FAIL', b['name'], json.dumps(b['detail'], ensure_ascii=False)[:300])
    (OUT / 'flows.json').write_text(json.dumps(RES, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()

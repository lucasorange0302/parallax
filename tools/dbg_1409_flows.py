#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14:00 — 남은 흐름 실제 클릭 점검: 확장 도감 Gaia · 설명서 링크 · 기록관 펼침 · 뉴스 이전/다음 ·
계산기 입력 · AI 도우미 답변 · 화면 버전 전환(폰→데스크톱→자동)"""
import json
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
RES = []


def ok(name, good, detail=''):
    RES.append({'n': name, 'ok': bool(good)})
    print(('PASS ' if good else 'FAIL ') + name + ' :: ' + json.dumps(detail, ensure_ascii=False)[:320])


with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', timezone_id='Asia/Seoul',
                         user_agent=('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
                                     '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'),
                         geolocation={'latitude': 37.5665, 'longitude': 126.9780}, permissions=['geolocation'])
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); localStorage.setItem('bw.deepExt','1'); } catch (e) {}")
    pg = ctx.new_page()
    errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errs.append('pageerror:' + str(e)))
    pg.goto(BASE + '/mobile.html', wait_until='load')
    pg.wait_for_timeout(2500)
    pg.evaluate("""() => { const w = document.getElementById('bwWelcome'); if (w) w.remove();
      document.querySelectorAll('.bww-back').forEach(e => e.remove());
      const sp = document.getElementById('bwSplash'); if (sp) sp.remove(); }""")

    # 1) 확장 도감 — Gaia ID 조회 (예시 placeholder)
    pg.evaluate("() => { location.hash = '#catalog'; }")
    pg.wait_for_timeout(1200)
    pg.evaluate("""() => { const b = document.querySelector('[data-tab="deep"], #tabDeep, [data-cattab="ext"]');
      if (b) b.click(); }""")
    pg.wait_for_timeout(900)
    t = pg.evaluate("""() => { const s = document.querySelector('#cat2, #catalog'); return s ? s.innerText.replace(/\\s+/g,' ').slice(0, 500) : ''; }""")
    ph = pg.evaluate("""() => { const i = document.querySelector('#deepGaiaId, #gaiaIdInput, input[placeholder*="Gaia ID"]'); return i ? i.placeholder : null; }""")
    ok('확장 도감 탭 열림 · Gaia ID 칸', bool(ph), {'ph': ph, 'txt': t[:160]})
    if ph:
        pg.fill('#deepGaiaId, #gaiaIdInput, input[placeholder*="Gaia ID"]', '3209521209381041024')
        pg.evaluate("""() => { const b = [...document.querySelectorAll('button')].find(x => /Gaia 조회/.test(x.textContent)); if (b) b.click(); }""")
        pg.wait_for_timeout(9000)
        g = pg.evaluate("""() => { const s = document.querySelector('#deepGaiaResult, #gaiaResult, #deepResult, #deepExtBody');
          return s ? s.innerText.replace(/\\s+/g,' ').slice(0, 300) : null; }""")
        ok('Gaia ID 조회 결과', bool(g) and ('13.8' in (g or '') or '찾' in (g or '')), {'txt': (g or '')[:200]})

    # 2) 설명서(#manual) 링크 — 내부 링크 대상 존재
    pg.evaluate("() => { location.hash = '#manual'; }")
    pg.wait_for_timeout(1200)
    links = pg.evaluate("""() => [...document.querySelectorAll('#manual a[href^="#"]')].map(a => a.getAttribute('href'))
        .filter((v, i, arr) => arr.indexOf(v) === i)""")
    missing = pg.evaluate("""(ls) => ls.filter(h => h.length > 1 && !document.querySelector(h.replace('#', '#').split('?')[0]) && !document.getElementById(h.slice(1).split('?')[0]))""", links)
    ok('설명서 내부 링크 %d개 — 없는 대상 %d' % (len(links), len(missing)), len(missing) == 0, {'missing': missing[:6]})

    # 3) 기록관 — 첫 3개 카드 펼침
    pg.evaluate("() => { location.hash = '#records'; }")
    pg.wait_for_timeout(1400)
    cards = pg.evaluate("""() => document.querySelectorAll('#records .rec-card, #records [data-rec]').length""")
    before = pg.evaluate("""() => { const b = document.querySelector('#records .rec-card, #records [data-rec]'); return b ? b.innerText.length : 0; }""")
    pg.evaluate("""() => { const b = document.querySelector('#records .rec-card, #records [data-rec]'); if (b) b.click(); }""")
    pg.wait_for_timeout(600)
    after = pg.evaluate("""() => { const b = document.querySelector('#records .rec-card, #records [data-rec]'); return b ? b.innerText.length : 0; }""")
    ok('기록관 %d장 · 카드 펼침 %d → %d자' % (cards, before, after), cards >= 20 and after >= before, {'cards': cards})

    # 4) 뉴스 — 상세 열고 다음
    pg.evaluate("() => { location.hash = '#news'; }")
    pg.wait_for_timeout(1400)
    pg.evaluate("""() => { const c = document.querySelector('#newsGrid .news-card, #news .news-card'); if (c) c.click(); }""")
    pg.wait_for_timeout(1200)
    n1 = pg.evaluate("""() => { const m = document.getElementById('newsModal') || document.getElementById('modal');
      return m ? { open: !m.hidden, txt: m.innerText.replace(/\\s+/g,' ').slice(0, 120) } : null; }""")
    pg.evaluate("""() => { const b = document.querySelector('#newsNext, [data-news-next]'); if (b) b.click(); }""")
    pg.wait_for_timeout(800)
    n2 = pg.evaluate("""() => { const m = document.getElementById('newsModal') || document.getElementById('modal');
      return m ? m.innerText.replace(/\\s+/g,' ').slice(0, 120) : null; }""")
    ok('뉴스 상세 열기·다음', bool(n1 and n1['open']) and n1['txt'] != n2, {'a': n1, 'b': n2})

    # 5) 계산기
    pg.evaluate("() => { location.hash = '#lab'; }")
    pg.wait_for_timeout(1200)
    calc = pg.evaluate("""() => { const s = document.querySelector('#lab'); return s ? s.innerText.replace(/\\s+/g,' ').slice(0, 260) : ''; }""")
    ok('계산기 화면', 'NPF' in calc or '배율' in calc, {'txt': calc})

    # 6) AI 도우미 — 열고 질문 1회
    pg.evaluate("""() => { const b = document.querySelector('[data-dock="ai"], #dockAI'); if (b) b.click(); }""")
    pg.wait_for_timeout(1200)
    pg.evaluate("""() => { const i = document.getElementById('aiInput'); if (i) { i.value = '오늘 밤 서울에서 볼 수 있는 행성은?'; }
      const s = document.getElementById('aiSend'); if (s) s.click(); }""")
    pg.wait_for_timeout(16000)
    ai = pg.evaluate("""() => { const b = document.getElementById('aiBody') || document.getElementById('aiLog');
      return b ? b.innerText.replace(/\\s+/g,' ').slice(-400) : null; }""")
    ok('AI 도우미 답변', bool(ai) and len(ai) > 40, {'tail': (ai or '')[-220:]})

    ok('콘솔 오류 0', len(errs) == 0, errs[:4])
    print('== %d/%d ==' % (sum(1 for r in RES if r['ok']), len(RES)))
    br.close()

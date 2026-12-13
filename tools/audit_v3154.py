#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PARALLAX v3.154 — 20개 화면 상태 × 기기 5종 전수 실브라우저 점검 (+ 전천 지도 이름표)

  · 상태 20개(핵심 4 + 허브 서브탭 9 + 단독 7) × 기기 5종(360·390·768·1024·1280)
  · 콘솔 오류·pageerror · 가로 넘침 · 깨진 이미지 · 빈 링크
  · 전천 지도: 이름표 겹침(1px 넘는 쌍) · 행성 이름표 강제 배치 · 이름표 수
  · 라이브 하늘: 토스트·「시야 중앙」 카드·⚙ 조작 줄·탭 바가 서로 겹치는지(실측)

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \\
        python3 tools/audit_v3154.py
  실서버: python3 tools/audit_v3154.py https://parallax-kr.vercel.app
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog',
          'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records',
          'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

PROBE = r"""() => {
  const de = document.documentElement;
  const over = Math.max(0, de.scrollWidth - de.clientWidth);
  function inScroller(el) {
    for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      const cs = getComputedStyle(p);
      if ((cs.overflowX === 'auto' || cs.overflowX === 'scroll' || cs.overflowX === 'hidden') &&
          p.scrollWidth > p.clientWidth + 1) return true;
    }
    return false;
  }
  const wide = [];
  if (over > 0) {
    document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
      if (el.getAttribute('aria-hidden') === 'true' || el.classList.contains('hero-glow')) return;
      const r = el.getBoundingClientRect();
      if (r.width > 0 && (r.right > de.clientWidth + 2 || r.left < -2) && !inScroller(el)) wide.push(el.className || el.tagName);
    });
  }
  const broken = [];
  document.querySelectorAll('img').forEach(im => {
    const r = im.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    if (im.complete && im.naturalWidth === 0 && im.getAttribute('src')) broken.push(im.getAttribute('src').slice(0, 90));
  });
  const dead = [];
  document.querySelectorAll('a[href]').forEach(a => {
    const r = a.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    const h = (a.getAttribute('href') || '').trim();
    if (!h || h === '#') dead.push((a.textContent || '').trim().slice(0, 24) || a.className);
  });
  return JSON.stringify({ over, wide: wide.slice(0, 5), broken: broken.slice(0, 5), dead: dead.slice(0, 5) });
}"""

LABELS = r"""() => {
  const svg = document.querySelector('#skyMap');
  const els = [...svg.querySelectorAll('.sky-con-name, .sky-star-label, .sky-planet-label, .sky-cardinal, .sky-label')];
  const boxes = els.map(e => { const r = e.getBoundingClientRect(); return { t: e.textContent, c: e.getAttribute('class'), x: r.x, y: r.y, w: r.width, h: r.height }; });
  const hits = [];
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
    const a = boxes[i], b = boxes[j];
    const ox = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x);
    const oy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y);
    if (ox > 1 && oy > 1) hits.push({ a: a.t, b: b.t, ox: Math.round(ox * 10) / 10, oy: Math.round(oy * 10) / 10 });
  }
  const fits = (window.LiveSky && LiveSky.mapLabels) ? LiveSky.mapLabels() : [];
  return JSON.stringify({ n: boxes.length, planet: boxes.filter(b => b.c === 'sky-planet-label').length,
    con: boxes.filter(b => b.c === 'sky-con-name').length, hits, forced: fits.filter(f => f.area > 0).length });
}"""

LIVEBOX = r"""() => {
  const box = s => { const e = document.querySelector(s); if (!e || e.hidden) return null;
    const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return null;
    return { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
             b: Math.round(r.bottom), r: Math.round(r.right) }; };
  const ix = (a, b) => (!a || !b) ? 0 : Math.max(0, Math.min(a.r, b.r) - Math.max(a.x, b.x)) *
                                        Math.max(0, Math.min(a.b, b.b) - Math.max(a.y, b.y));
  const out = { toast: box('#toast'), card: box('#liveCenterCard'), quick: box('.live-quick'), tab: box('.tabbar') };
  out.hit = { toast_card: ix(out.toast, out.card), toast_quick: ix(out.toast, out.quick),
              toast_tab: ix(out.toast, out.tab), card_quick: ix(out.card, out.quick) };
  return JSON.stringify(out);
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    fails = []
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob) in DEVICES:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                rows = {}
                for v in STATES:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(600 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1500)
                    rows[v] = json.loads(pg.evaluate(PROBE))
                bad = {k: r for k, r in rows.items() if r['over'] > 0 or r['wide'] or r['broken'] or r['dead']}
                print('[%dx%d] %s' % (w, h, page))
                for k in STATES:
                    r = rows[k]
                    if k in bad:
                        print('   %-12s 넘침 %d · 밖 %s · 깨짐 %s · 링크 %s' % (k, r['over'], r['wide'], r['broken'], r['dead']))
                if bad:
                    fails.append((w, h, bad))
                print('   콘솔 오류 %d %s' % (len(errs), errs[:3]))
                if errs:
                    fails.append((w, h, {'errs': errs[:5]}))

                # 전천 지도 이름표 — 시각 3개
                lb_all = []
                for t in ['20:13', '05:00', '23:30']:
                    pg.evaluate("(t) => { OneulBam.setViewDate(t.slice(0, 10), t.slice(11)); }", '2026-12-13T' + t)
                    pg.wait_for_timeout(420)
                    lb_all.append((t, json.loads(pg.evaluate(LABELS))))
                for t, lb in lb_all:
                    if lb['hits'] or lb['forced'] or lb['planet'] < 3 or lb['con'] < 18:
                        print('   [skymap %s] 이름표 %d · 별자리 %d · 행성 %d · 겹침 %s · 강제 %d'
                              % (t, lb['n'], lb['con'], lb['planet'], lb['hits'], lb['forced']))
                        fails.append((w, h, {'skymap': t, **lb}))
                print('   [skymap] 이름표 %s · 겹침 0 · 강제 0'
                      % '/'.join('%d' % lb['n'] for _, lb in lb_all))

                # 라이브 하늘 하단 UI 겹침
                pg.evaluate("location.hash = '#live'")
                pg.wait_for_timeout(1600)
                pg.evaluate("() => OneulBam.toast('✨ 별자리 숨김 — 별·은하수·행성·달만 보입니다.')")
                pg.wait_for_timeout(450)
                lv = json.loads(pg.evaluate(LIVEBOX))
                print('   [live] 겹침 %s' % lv['hit'])
                if lv['hit']['toast_card'] or lv['hit']['toast_quick'] or lv['hit']['toast_tab'] or lv['hit']['card_quick']:
                    fails.append((w, h, {'live': lv['hit']}))
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()
    print('\n요약 — 문제 묶음 %d개' % len(fails))
    for f in fails:
        print(' ', json.dumps(f, ensure_ascii=False)[:300])


if __name__ == '__main__':
    main()

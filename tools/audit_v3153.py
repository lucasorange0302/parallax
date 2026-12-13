#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PARALLAX v3.153 — 20개 화면 상태 × 기기 5종 전수 실브라우저 점검 (+ 뉴스 카드 본문)

  · 상태 20개(핵심 4 + 허브 서브탭 13 + 단독 3) × 기기 5종(360·390·768·1024·1280)
  · 콘솔 오류·pageerror · 가로 넘침 · 깨진 이미지 · 빈 링크
  · 라이브 하늘: 토스트·「시야 중앙」 카드·⚙ 조작 줄·탭 바가 서로 겹치는지(실측)
  · 토스트가 낱말 중간에서 끊기는지(줄 끝 글자 검사) · 폭이 반쪽(50%)에 갇히는지
  · 뉴스: 카드 본문에 사이트 메뉴·안내문(「Today’s APOD … Archive Submissions」)·
    「The post … appeared first on …」·「[…]」· NASA 학습 자료가 남아 있는지

  로컬: LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \
        python3 tools/audit_v3153.py
  실서버: python3 tools/audit_v3153.py https://parallax-kr.vercel.app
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

# 라이브 하늘 하단 UI — 토스트·시야 중앙 카드·조작 줄·탭 바·확대 열의 실제 자리
LIVEBOX = r"""() => {
  const box = s => { const e = document.querySelector(s); if (!e || e.hidden) return null;
    const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return null;
    return { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height),
             b: Math.round(r.bottom), r: Math.round(r.right), t: (e.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 48) }; };
  const ix = (a, b) => (!a || !b) ? 0 : Math.max(0, Math.min(a.r, b.r) - Math.max(a.x, b.x)) *
                                        Math.max(0, Math.min(a.b, b.b) - Math.max(a.y, b.y));
  const out = { vw: innerWidth, vh: innerHeight,
    toast: box('#toast'), card: box('#liveCenterCard'), quick: box('.live-quick'),
    zoom: box('.live-zoom'), tab: box('.tabbar') };
  out.hit = { toast_card: ix(out.toast, out.card), toast_quick: ix(out.toast, out.quick),
              toast_tab: ix(out.toast, out.tab), card_quick: ix(out.card, out.quick),
              card_zoom: ix(out.card, out.zoom), card_tab: ix(out.card, out.tab) };
  /* 토스트·카드의 줄 나눔 — 줄 끝이 낱말 중간이면 잡습니다 */
  const lines = el => {
    if (!el) return [];
    const r = document.createRange(), t = el.textContent || '', out = [];
    let prev = null, start = 0;
    for (let i = 0; i <= t.length; i++) {
      r.setStart(el.firstChild || el, Math.min(i, (el.firstChild || el).length || 0));
      r.setEnd(el.firstChild || el, Math.min(i, (el.firstChild || el).length || 0));
      const y = r.getBoundingClientRect().top;
      if (prev !== null && Math.abs(y - prev) > 2) { out.push(t.slice(start, i).trim()); start = i; }
      prev = y;
    }
    out.push(t.slice(start).trim());
    return out.filter(Boolean);
  };
  out.toastLines = out.toast ? lines(document.getElementById('toast')) : [];
  out.cardLines = out.card ? lines(document.getElementById('liveCenterCard')) : [];
  return JSON.stringify(out);
}"""

NEWSBOX = r"""() => {
  const cards = [...document.querySelectorAll('#news .news-card')];
  const JUNK = /Today[’']s APOD|Archive Submissions|appeared first on|\[…\]|BEGINNER/i;
  return JSON.stringify({
    n: cards.length,
    bad: cards.filter(c => JUNK.test(c.textContent)).map(c => c.textContent.slice(0, 60)).slice(0, 3),
    edu: cards.filter(c => /BEGINNER/i.test(c.textContent)).length,
    empty: cards.filter(c => !(c.querySelector('.nc-sum') || {}).textContent).length,
  });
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
                    pg.wait_for_timeout(600 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1600)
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

                # 라이브 하늘 하단 UI 겹침 — 실제 토스트를 띄워 잼
                pg.evaluate("location.hash = '#live'")
                pg.wait_for_timeout(1800)
                pg.evaluate("() => OneulBam.toast('✨ 별자리 숨김 — 별·은하수·행성·달만 보입니다.')")
                pg.wait_for_timeout(450)
                lb = json.loads(pg.evaluate(LIVEBOX))
                print('   [live] toast %s' % lb['toast'])
                print('   [live] card  %s / quick %s / tab %s' % (lb['card'], lb['quick'], lb['tab']))
                print('   [live] 겹침 %s / 토스트 줄 %s / 카드 줄 %s' % (lb['hit'], lb['toastLines'], lb['cardLines']))
                if lb['hit']['toast_card'] or lb['hit']['toast_quick'] or lb['hit']['toast_tab']:
                    fails.append((w, h, {'live_toast_overlap': lb['hit']}))
                if lb['hit']['card_quick'] or lb['hit']['card_zoom'] or lb['hit']['card_tab']:
                    fails.append((w, h, {'live_card_overlap': lb['hit']}))
                if lb['toast'] and lb['toast']['w'] < min(300, lb['vw'] * 0.6):
                    fails.append((w, h, {'toast_too_narrow': lb['toast']}))
                # 낱말 중간 끊김 — 줄이 「다」·「요」처럼 1~2글자만 남으면 의심
                short = [l for l in lb['toastLines'] if len(l) <= 2]
                if short:
                    fails.append((w, h, {'toast_orphan_line': short}))
                pg.evaluate("document.getElementById('toast').classList.remove('show')")

                # 뉴스 — 카드 본문에 사이트 메뉴·안내문·학습 자료가 남았는지(실측)
                pg.evaluate("location.hash = '#news'")
                pg.wait_for_timeout(6000)
                nw = json.loads(pg.evaluate(NEWSBOX))
                print('   [news] 카드 %d · 메뉴/보일러플레이트 %d · 학습자료 %d · 빈 본문 %d'
                      % (nw['n'], len(nw['bad']), nw['edu'], nw['empty']))
                if nw['bad'] or nw['edu'] or nw['empty'] or nw['n'] < 10:
                    fails.append((w, h, {'news': nw}))
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()
    print('\n요약 — 문제 묶음 %d개' % len(fails))
    for f in fails:
        print(' ', f)


if __name__ == '__main__':
    main()

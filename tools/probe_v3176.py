#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PARALLAX v3.176 후보 찾기 — 화면 품질 계측(터치 크기·글자 잘림·겹침·접근성 이름·작은 글자·대비)

  python3 tools/probe_v3176.py https://parallax-kr.vercel.app [상태...]
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
STATES = sys.argv[2:] or ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan',
                          'board', 'mysky', 'learn', 'guide', 'glossary', 'science',
                          'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']

PROBE = r"""() => {
  const de = document.documentElement;
  const vis = el => { const s = getComputedStyle(el); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity === 0) return false;
    const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const inScroller = el => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      const cs = getComputedStyle(p); if ((cs.overflowX === 'auto' || cs.overflowX === 'scroll' || cs.overflowX === 'hidden') && p.scrollWidth > p.clientWidth + 1) return true; } return false; };
  const out = {};

  /* 1. 터치 크기 — 누를 수 있는 것 중 한 변이 40px 미만 */
  const small = [];
  document.querySelectorAll('button, a[href], [role="button"], input[type="checkbox"], input[type="radio"], select, summary').forEach(el => {
    if (!vis(el) || el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect();
    if (r.bottom < -50 || r.top > innerHeight + 2000) return;
    if (r.width < 40 || r.height < 40) {
      const label = (el.getAttribute('aria-label') || el.textContent || el.value || el.className || '').replace(/\s+/g, ' ').trim().slice(0, 40);
      small.push({ w: Math.round(r.width), h: Math.round(r.height), cls: (el.className || '').toString().slice(0, 40), label, y: Math.round(r.y) });
    }
  });
  out.small = small.slice(0, 30);
  out.smallN = small.length;

  /* 2. 글자 잘림 — overflow hidden 인데 내용이 더 넓음 */
  const clipped = [];
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    if (!vis(el) || !el.textContent || !el.textContent.trim()) return;
    const cs = getComputedStyle(el);
    if (cs.textOverflow === 'ellipsis') return;
    if ((cs.overflowX === 'hidden' || cs.overflow === 'hidden') && cs.whiteSpace !== 'normal' && el.scrollWidth > el.clientWidth + 2) {
      clipped.push({ cls: (el.className || '').toString().slice(0, 44), sw: el.scrollWidth, cw: el.clientWidth, t: el.textContent.trim().slice(0, 40) });
    }
  });
  out.clipped = clipped.slice(0, 20);
  out.clippedN = clipped.length;

  /* 3. 글자 겹침 — 형제 글자 요소끼리 (면적의 15% 이상) */
  const over = [];
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(p => {
    if (!vis(p)) return;
    const kids = Array.from(p.children).filter(c => vis(c) && c.textContent && c.textContent.trim());
    if (kids.length < 2 || kids.length > 12) return;
    for (let i = 0; i < kids.length; i++) for (let j = i + 1; j < kids.length; j++) {
      const a = kids[i].getBoundingClientRect(), b = kids[j].getBoundingClientRect();
      const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (ox > 2 && oy > 2) {
        const area = ox * oy, small = Math.min(a.width * a.height, b.width * b.height);
        if (area / small > 0.15) over.push({ a: (kids[i].className || '').toString().slice(0, 34) || kids[i].tagName,
          b: (kids[j].className || '').toString().slice(0, 34) || kids[j].tagName,
          pct: Math.round(100 * area / small), t: kids[i].textContent.trim().slice(0, 24) });
      }
    }
  });
  out.overlap = over.slice(0, 20);
  out.overlapN = over.length;

  /* 4. 이미지 alt · 5. 중복 id · 6. 이름 없는 포커스 요소 */
  const noAlt = [];
  document.querySelectorAll('img').forEach(im => { if (vis(im) && im.getAttribute('alt') === null) noAlt.push((im.getAttribute('src') || '').slice(0, 50)); });
  out.noAlt = noAlt.slice(0, 10);
  const ids = {}, dup = [];
  document.querySelectorAll('[id]').forEach(e => { ids[e.id] = (ids[e.id] || 0) + 1; });
  Object.keys(ids).forEach(k => { if (ids[k] > 1) dup.push(k + '×' + ids[k]); });
  out.dupIds = dup.slice(0, 10);
  const noName = [];
  document.querySelectorAll('button, a[href], [role="button"]').forEach(el => {
    if (!vis(el)) return;
    const name = (el.getAttribute('aria-label') || el.getAttribute('title') || el.textContent || '').replace(/\s+/g, ' ').trim();
    if (!name) noName.push((el.className || el.tagName).toString().slice(0, 40));
  });
  out.noName = noName.slice(0, 10);

  /* 7. 작은 글자 — 9px 미만 보이는 글자 */
  const tiny = [];
  const walker = document.createTreeWalker(document.querySelector('section[data-view]:not([hidden])') || document.body, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const t = walker.currentNode; const txt = (t.textContent || '').trim();
    if (!txt) continue;
    const el = t.parentElement; if (!el || !vis(el)) continue;
    const fs = parseFloat(getComputedStyle(el).fontSize);
    if (fs < 9.5) tiny.push({ fs: fs, cls: (el.className || el.tagName).toString().slice(0, 34), t: txt.slice(0, 30) });
  }
  out.tiny = tiny.slice(0, 20);
  out.tinyN = tiny.length;

  /* 8. 대비 — 본문 글자색 vs 실제 배경(가장 가까운 불투명 배경) */
  const lum = c => { const m = c.map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * m[0] + 0.7152 * m[1] + 0.0722 * m[2]; };
  const parse = c => { const m = c.match(/[\d.]+/g); return m ? m.map(Number) : null; };
  const bgOf = el => { for (let p = el; p; p = p.parentElement) { const b = parse(getComputedStyle(p).backgroundColor);
      if (b && (b.length < 4 || b[3] > 0.55) && !(b[0] === 0 && b[1] === 0 && b[2] === 0 && b[3] === 0)) return b; } return [8, 10, 18]; };
  const low = [];
  document.querySelectorAll('section[data-view]:not([hidden]) *').forEach(el => {
    if (!vis(el)) return;
    const own = Array.from(el.childNodes).some(n => n.nodeType === 3 && n.textContent.trim().length > 1);
    if (!own) return;
    const cs = getComputedStyle(el);
    const fg = parse(cs.color); if (!fg) return;
    const bg = bgOf(el);
    const L1 = lum(fg.slice(0, 3)), L2 = lum(bg.slice(0, 3));
    const ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
    const fs = parseFloat(cs.fontSize) * (cs.fontWeight >= 700 ? 1 : 1);
    const need = (fs >= 24 || (fs >= 18.66 && +cs.fontWeight >= 700)) ? 3.0 : 4.5;
    if (ratio < need) low.push({ r: +ratio.toFixed(2), fs: fs, cls: (el.className || el.tagName).toString().slice(0, 34), t: el.textContent.trim().slice(0, 28) });
  });
  out.lowContrast = low.slice(0, 24);
  out.lowContrastN = low.length;
  out.vw = innerWidth;
  return JSON.stringify(out);
}"""


def main():
    srv, base = (None, BASE) if BASE else T.local_server()
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(args=['--no-sandbox'])
            for (w, h, mob) in [(390, 844, True), (1280, 800, False)]:
                page = 'mobile.html' if w < 700 else 'desktop.html'
                ctx, pg, errs = T.open_page(br, base, page, '#today', viewport=(w, h), mobile=mob)
                pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
                for v in STATES:
                    pg.evaluate("location.hash = '#%s'" % v)
                    pg.wait_for_timeout(600 if v not in ('live', 'skymap', 'sites', 'spacearchive') else 1600)
                    r = json.loads(pg.evaluate(PROBE))
                    print('=== [%dx%d] #%s  small %d · clipped %d · overlap %d · noAlt %d · dup %s · noName %d · tiny %d · lowContrast %d'
                          % (w, h, v, r['smallN'], r['clippedN'], r['overlapN'], len(r['noAlt']), r['dupIds'], len(r['noName']), r['tinyN'], r['lowContrastN']))
                    for k in ('small', 'clipped', 'overlap', 'noAlt', 'noName', 'tiny', 'lowContrast'):
                        if r[k]:
                            print('   %s: %s' % (k, json.dumps(r[k][:8], ensure_ascii=False)))
                ctx.close()
            br.close()
    finally:
        if srv:
            srv.shutdown()


if __name__ == '__main__':
    main()

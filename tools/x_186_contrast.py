#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""대비 실측 v2 — 알파 합성 수정판. 20화면 × (390·1280·레드 390)."""
import json, sys
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

CONTRAST = r"""() => {
  const parse = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(',').map(x => parseFloat(x.trim()));
    return {r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1}; };
  const lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); };
    return .2126 * f(c.r) + .7152 * f(c.g) + .0722 * f(c.b); };
  const over = (fg, bg) => ({r: fg.r * fg.a + bg.r * (1 - fg.a), g: fg.g * fg.a + bg.g * (1 - fg.a),
    b: fg.b * fg.a + bg.b * (1 - fg.a), a: fg.a + bg.a * (1 - fg.a)});
  const bgOf = el => {
    let e = el, acc = null;
    while (e && e.nodeType === 1) {
      const s = getComputedStyle(e);
      if (s.backgroundImage && s.backgroundImage !== 'none') return null;
      const c = parse(s.backgroundColor);
      if (c && c.a > 0) { acc = acc ? over(acc, c) : c; if (acc.a >= .999) return acc; }
      e = e.parentElement;
    }
    const base = parse(getComputedStyle(document.body).backgroundColor) || {r: 5, g: 7, b: 15, a: 1};
    return acc ? over(acc, base) : base;
  };
  const out = []; const seen = {};
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
  let n;
  while ((n = walker.nextNode())) {
    const t = (n.nodeValue || '').trim();
    if (!/[\uAC00-\uD7A3A-Za-z0-9]/.test(t)) continue;      // 이모지·기호만 있는 글자는 제외
    if (t.length < 2) continue;
    const el = n.parentElement; if (!el) continue;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) continue;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity < .5) continue;
    if (s.webkitBackgroundClip === 'text' || s.backgroundClip === 'text') continue;   // 그라데이션 글자
    const fg = parse(s.color); if (!fg || fg.a < .3) continue;
    const bg = bgOf(el); if (!bg) continue;
    const f2 = over(fg, bg);
    const L1 = lum(f2), L2 = lum(bg);
    const ratio = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
    const size = parseFloat(s.fontSize), weight = +s.fontWeight || 400;
    const large = size >= 24 || (size >= 18.66 && weight >= 700);
    const need = large ? 3 : 4.5;
    if (ratio < need) {
      const cls = (el.className || el.tagName).toString().split(' ').slice(0, 2).join('.');
      const key = cls + '|' + s.color + '|' + Math.round(size);
      seen[key] = (seen[key] || 0) + 1;
      if (seen[key] <= 2 && out.length < 30) out.push({cls: cls.slice(0, 40), t: t.slice(0, 24),
        size: Math.round(size), w: weight, ratio: +ratio.toFixed(2), need,
        fg: s.color, bg: 'rgb(' + Math.round(bg.r) + ',' + Math.round(bg.g) + ',' + Math.round(bg.b) + ')'});
    }
  }
  return JSON.stringify(out);
}"""

res = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, mob, red) in [(390, True, False), (1280, False, False), (390, True, True)]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE, page, '#today', viewport=(w, 844 if mob else 800), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        if red:
            pg.evaluate("() => { document.body.classList.add('red'); }")
        tag = ('red' if red else str(w))
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(400)
            res[tag + '/' + st] = json.loads(pg.evaluate(CONTRAST))
        ctx.close()
    br.close()
allrows = {}
for k, v in res.items():
    for row in v:
        allrows.setdefault(row['cls'] + ' | ' + row['fg'] + ' | ' + str(row['size']), []).append((k, row['ratio'], row['t'], row['bg']))
print('=== 대비 미달 화면:', sum(1 for v in res.values() if v), '/', len(res))
print('=== 미달 항목 종류:', len(allrows))
for k, v in sorted(allrows.items(), key=lambda x: -len(x[1])):
    print('%-70s n=%2d 예:%s %s ratio=%s bg=%s' % (k[:70], len(v), v[0][0], v[0][2], v[0][1], v[0][3]))
json.dump(res, open('/workspace/tmp/x186_contrast.json', 'w'), ensure_ascii=False, indent=1)

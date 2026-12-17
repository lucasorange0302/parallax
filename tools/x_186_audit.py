#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""탐색 v3.186 — 20화면 × 5기기 전수(넘침·콘솔·깨진 이미지·빈 링크) + 대비·타이포 실측."""
import json, sys, pathlib
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']
DEVICES = [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]

SCAN = r"""() => {
  const de = document.documentElement;
  const broken = [], emptyA = [];
  document.querySelectorAll('img').forEach(im => {
    const r = im.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    if (im.complete && im.naturalWidth === 0 && im.getAttribute('src')) broken.push(im.getAttribute('src').slice(0, 60));
  });
  document.querySelectorAll('a[href]').forEach(a => {
    const h = a.getAttribute('href');
    const r = a.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    if (!h || h === '#' || h === 'javascript:void(0)') emptyA.push((a.innerText || '').trim().slice(0, 30));
  });
  return JSON.stringify({over: Math.max(0, de.scrollWidth - de.clientWidth), broken, emptyA: emptyA.slice(0, 5)});
}"""

# 대비: 화면에 보이는 글자 노드를 모아 색 vs 실효 배경 대비비 계산
CONTRAST = r"""() => {
  const parse = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(',').map(x => parseFloat(x.trim()));
    return {r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1}; };
  const lum = c => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); };
    return .2126 * f(c.r) + .7152 * f(c.g) + .0722 * f(c.b); };
  const blend = (fg, bg) => ({r: fg.r * fg.a + bg.r * (1 - fg.a), g: fg.g * fg.a + bg.g * (1 - fg.a), b: fg.b * fg.a + bg.b * (1 - fg.a), a: 1});
  const bgOf = el => {
    let e = el, acc = null;
    while (e && e !== document.documentElement.parentNode) {
      const s = getComputedStyle(e);
      if (s.backgroundImage && s.backgroundImage !== 'none') return null;
      const c = parse(s.backgroundColor);
      if (c && c.a > 0) { acc = acc ? blend(acc, c) : c; if (acc.a >= .999) return acc; }
      e = e.parentElement;
    }
    return acc || {r: 255, g: 255, b: 255, a: 1};
  };
  const out = [];
  const seen = {};
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
  let n;
  while ((n = walker.nextNode())) {
    const t = (n.nodeValue || '').trim();
    if (t.length < 2) continue;
    const el = n.parentElement;
    if (!el) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) continue;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity < .5) continue;
    const fg = parse(s.color); if (!fg) continue;
    const bg = bgOf(el); if (!bg) continue;
    const f2 = blend(fg, bg);
    const L1 = lum(f2), L2 = lum(bg);
    const ratio = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
    const size = parseFloat(s.fontSize), weight = +s.fontWeight || 400;
    const large = size >= 24 || (size >= 18.66 && weight >= 700);
    const need = large ? 3 : 4.5;
    if (ratio < need * 0.98) {
      const key = (el.className || el.tagName).toString().slice(0, 40) + '|' + s.color + '|' + Math.round(size);
      if (!seen[key]) { seen[key] = 0; }
      seen[key]++;
      if (seen[key] <= 3 && out.length < 22) out.push({cls: (el.className || el.tagName).toString().slice(0, 44),
        t: t.slice(0, 30), size: Math.round(size), w: weight, ratio: +ratio.toFixed(2), need,
        fg: s.color, bg: 'rgb(' + Math.round(bg.r) + ',' + Math.round(bg.g) + ',' + Math.round(bg.b) + ')'});
    }
  }
  return JSON.stringify(out);
}"""

TYP = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  if (!sec) return 'null';
  const rows = [];
  sec.querySelectorAll('h1,h2,h3,h4,.sec-title,.card-title,.view-title').forEach(h => {
    const r = h.getBoundingClientRect();
    if (r.height < 4) return;
    const s = getComputedStyle(h);
    rows.push({tag: h.tagName, cls: (h.className || '').toString().slice(0, 30), size: s.fontSize,
      w: s.fontWeight, ls: s.letterSpacing, lh: s.lineHeight, mt: s.marginTop, mb: s.marginBottom,
      t: (h.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 22)});
  });
  return JSON.stringify(rows.slice(0, 20));
}"""


def run():
    res = {'base': BASE, 'screens': {}, 'contrast': {}, 'typ': {}}
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob) in DEVICES:
            page = 'mobile.html' if mob else 'desktop.html'
            ctx, pg, errs = T.open_page(br, BASE, page, '#today', viewport=(w, h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            for st in STATES:
                pg.evaluate("s => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(420)
                d = json.loads(pg.evaluate(SCAN))
                key = '%d/%s' % (w, st)
                res['screens'][key] = {'over': d['over'], 'broken': d['broken'], 'emptyA': d['emptyA']}
                if w in (390, 1280):
                    res['contrast'][key] = json.loads(pg.evaluate(CONTRAST))
                    res['typ'][key] = json.loads(pg.evaluate(TYP))
            res['console'] = res.get('console', [])
            if errs:
                res['console'].append((w, errs[:2]))
            ctx.close()
        # 레드라이트 모드 390
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        pg.evaluate("() => { document.documentElement.classList.add('redlight'); try { localStorage.setItem('bw.redlight','1'); } catch(e){} }")
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(380)
            res['contrast']['red/' + st] = json.loads(pg.evaluate(CONTRAST))
        ctx.close()
        br.close()
    pathlib.Path('/workspace/tmp/x186_audit.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    # 요약
    bad = {k: v for k, v in res['screens'].items() if v['over'] or v['broken'] or v['emptyA']}
    print('화면 문제:', len(bad))
    for k, v in list(bad.items())[:12]:
        print(' ', k, v)
    print('콘솔:', res.get('console'))
    print('대비 미달 화면 수:', sum(1 for k, v in res['contrast'].items() if v))
    for k, v in list(res['contrast'].items()):
        if v:
            print(' ', k, len(v), v[:3])
    print('TYP 390 samples:')
    for st in ['today', 'catalog', 'plan', 'learn']:
        print(' ', st, json.dumps(res['typ'].get('390/' + st), ensure_ascii=False)[:600])


run()

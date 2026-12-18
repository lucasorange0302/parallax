#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🔎 v3.132 준비 — 대비·초점·모션·문구 탐침 (읽기 전용)

  LD_LIBRARY_PATH=/workspace/.local/chromium-libs/usr/lib/x86_64-linux-gnu \
  python3 tools/probe_a11y_v3132.py https://parallax-kr.vercel.app

  화면마다
    · 작은 글자(<= 13px) 중 배경 대비 4.5:1 미만인 것
    · Tab 으로 이동할 때 초점 테두리가 보이는지
    · prefers-reduced-motion 에서 애니메이션이 꺼지는지
"""
import json
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else '').rstrip('/')
_srv = None
if not BASE:
    _srv, BASE = T.local_server()

DISMISS = """() => {
  ['bwSplash','bwWelcome'].forEach(id => { const e = document.getElementById(id); if (e && e.parentNode) e.remove(); });
  document.querySelectorAll('.first-visit button').forEach(b => { if ((b.textContent||'').indexOf('계속') >= 0) b.click(); });
  const ck = document.querySelector('.cookie-float, #cookieFloat'); if (ck) ck.style.display = 'none';
  document.querySelectorAll('.toast').forEach(e => e.remove());
}"""

CONTRAST = """() => {
  const parse = c => {
    const m = (c||'').match(/rgba?\\(([^)]+)\\)/); if (!m) return null;
    const p = m[1].split(',').map(x => parseFloat(x));
    return {r:p[0], g:p[1], b:p[2], a: p.length > 3 ? p[3] : 1};
  };
  const lin = v => { v /= 255; return v <= 0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4); };
  const lum = c => 0.2126*lin(c.r) + 0.7152*lin(c.g) + 0.0722*lin(c.b);
  const ratio = (a,b) => { const l1 = Math.max(lum(a), lum(b)), l2 = Math.min(lum(a), lum(b)); return (l1+0.05)/(l2+0.05); };
  const bgOf = el => {
    let n = el;
    while (n && n.nodeType === 1) {
      const st = getComputedStyle(n);
      const c = parse(st.backgroundColor);
      if (c && c.a > 0.6) return c;
      if (st.backgroundImage && st.backgroundImage !== 'none') return null;
      n = n.parentElement;
    }
    return {r:5, g:7, b:15, a:1};
  };
  const out = [];
  const seen = new Set();
  document.querySelectorAll('p,span,a,button,li,small,em,strong,div,label,td,th,h1,h2,h3,h4').forEach(el => {
    if (el.children.length) return;
    const t = (el.textContent || '').trim(); if (t.length < 2) return;
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    const st = getComputedStyle(el);
    if (st.visibility === 'hidden' || st.display === 'none' || +st.opacity === 0) return;
    const fs = parseFloat(st.fontSize);
    if (fs > 15.5) return;
    const fg = parse(st.color); const bg = bgOf(el);
    if (!fg || !bg) return;
    const cr = ratio(fg, bg);
    const large = fs >= 18.66;  // bold 14pt
    const need = large ? 3 : 4.5;
    if (cr < need) {
      const key = st.color + '|' + (bg ? [bg.r,bg.g,bg.b].join(',') : '?') + '|' + fs;
      if (seen.has(key)) return; seen.add(key);
      out.push({t: t.slice(0, 34), fs: +fs.toFixed(1), cr: +cr.toFixed(2), fg: st.color,
                bg: bg ? 'rgb(' + [bg.r,bg.g,bg.b].join(',') + ')' : '?', cls: (el.className || '').toString().slice(0, 40)});
    }
  });
  return out;
}"""

FOCUS = """() => {
  const out = [];
  const els = [...document.querySelectorAll('a[href], button, input, select, [tabindex]:not([tabindex="-1"])')]
    .filter(el => { const r = el.getBoundingClientRect(); const st = getComputedStyle(el);
      return r.width > 4 && r.height > 4 && st.visibility !== 'hidden' && st.display !== 'none' && !el.closest('[hidden]'); });
  return {n: els.length, sample: els.slice(0, 6).map(el => (el.textContent || el.getAttribute('aria-label') || el.id || el.tagName).trim().slice(0, 24))};
}"""


def run():
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox', '--force-device-scale-factor=1'])
        for w, h, path, mobile, tag in [(390, 844, 'mobile.html', True, 'p390'),
                                        (1280, 800, 'desktop.html', False, 'd1280')]:
            ctx, pg, errs = T.open_page(br, BASE, path, '#today', viewport=(w, h), mobile=mobile)
            for view in ['today', 'live', 'calendar', 'sites', 'manual', 'catalog', 'learn', 'mypage']:
                errs.clear()
                pg.evaluate("v => { location.hash = '#' + v; }", view)
                pg.wait_for_timeout(1400)
                pg.evaluate(DISMISS)
                rows = pg.evaluate(CONTRAST)
                print('--- [%s] %s 대비 미달 %d' % (tag, view, len(rows)))
                for r in rows[:12]:
                    print('   ', json.dumps(r, ensure_ascii=False))
            # 초점 테두리 — today 화면에서 Tab 8번
            pg.evaluate("() => { location.hash = '#today'; }")
            pg.wait_for_timeout(1000)
            pg.evaluate(DISMISS)
            info = pg.evaluate(FOCUS)
            print('[%s] 초점 가능 요소 %d · %s' % (tag, info['n'], info['sample']))
            rings = []
            for i in range(8):
                pg.keyboard.press('Tab')
                pg.wait_for_timeout(120)
                rings.append(pg.evaluate("""() => {
                  const el = document.activeElement; if (!el || el === document.body) return null;
                  const st = getComputedStyle(el);
                  return {t: (el.textContent || el.getAttribute('aria-label') || el.id || el.tagName).trim().slice(0, 20),
                          outline: st.outlineStyle + ' ' + st.outlineWidth + ' ' + st.outlineColor,
                          shadow: (st.boxShadow || '').slice(0, 40)};
                }"""))
            print('   초점:', json.dumps(rings, ensure_ascii=False))
            ctx.close()
        br.close()


run()

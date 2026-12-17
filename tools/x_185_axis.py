#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.185 후보 축 측정 — 실서버(v3.184)에서
  ① 글자 대비(contrast) 4.5 미만  ② 잘린 글자(ellipsis 없이 clip)  ③ 소제목 크기 위계
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

JS = r"""() => {
  const parse = c => {
    const m = (c || '').match(/rgba?\(([^)]+)\)/);
    if (!m) return null;
    const p = m[1].split(',').map(x => parseFloat(x));
    return {r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1};
  };
  const lum = c => {
    const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); };
    return .2126 * f(c.r) + .7152 * f(c.g) + .0722 * f(c.b);
  };
  const mix = (top, bot) => ({r: top.r * top.a + bot.r * (1 - top.a), g: top.g * top.a + bot.g * (1 - top.a),
                              b: top.b * top.a + bot.b * (1 - top.a), a: 1});
  const effBg = el => {
    let c = {r: 0, g: 0, b: 0, a: 1}, n = el, stack = [];
    while (n && n.nodeType === 1) {
      const s = getComputedStyle(n), b = parse(s.backgroundColor);
      if (b && b.a > 0) { stack.push(b); if (b.a >= .999) break; }
      n = n.parentElement;
    }
    for (let i = stack.length - 1; i >= 0; i--) c = mix(stack[i], c);
    return c;
  };
  const ratio = (a, b) => {
    const l1 = lum(a), l2 = lum(b);
    return (Math.max(l1, l2) + .05) / (Math.min(l1, l2) + .05);
  };
  const sec = document.querySelector('section[data-view]:not([hidden])');
  if (!sec) return '{}';
  const low = [], clipped = [], heads = [];
  sec.querySelectorAll('*').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) return;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity === 0) return;
    // --- 텍스트 잎 요소만
    const own = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()).map(n => n.textContent.trim()).join(' ');
    if (own) {
      const fg0 = parse(s.color);
      const bg = effBg(el);
      const fg = fg0 && fg0.a < 1 ? mix(fg0, bg) : fg0;
      const fs = parseFloat(s.fontSize), fw = +s.fontWeight || 400;
      if (fg && bg) {
        const cr = ratio(fg, bg);
        const large = fs >= 24 || (fs >= 18.66 && fw >= 700);
        if (cr < (large ? 3 : 4.5)) {
          low.push({cls: (el.className || el.tagName).toString().slice(0, 30), t: own.slice(0, 30),
                    cr: Math.round(cr * 100) / 100, fs, fg: s.color, bg: 'rgb(' + [bg.r, bg.g, bg.b].map(v => Math.round(v)).join(',') + ')'});
        }
      }
      if (el.scrollWidth > el.clientWidth + 1 && s.overflowX !== 'visible' && s.textOverflow !== 'ellipsis') {
        clipped.push({cls: (el.className || el.tagName).toString().slice(0, 30), t: own.slice(0, 40),
                      sw: el.scrollWidth, cw: el.clientWidth, ch: el.clientHeight, sh: el.scrollHeight,
                      ov: s.overflow});
      }
    }
    // --- 소제목 후보
    const cls = (el.className || '').toString();
    if (/^(sec-title|section-title|block-title|panel-title|h2|h3)$/.test(cls) || el.tagName === 'H2' || el.tagName === 'H3') {
      heads.push({tag: el.tagName, cls: cls.slice(0, 30), fs: parseFloat(s.fontSize), fw: s.fontWeight,
                  t: (el.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 26)});
    }
  });
  return JSON.stringify({low, clipped, heads});
}"""


def main():
    out = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for (w, h, mob) in [(1280, 900, False), (390, 844, True)]:
            ctx, pg, errs = T.open_page(br, BASE, 'desktop.html' if not mob else 'mobile.html', '#today',
                                        viewport=(w, h), mobile=mob)
            pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
            for st in STATES:
                pg.evaluate("s => { location.hash = '#' + s; }", st)
                pg.wait_for_timeout(700)
                d = json.loads(pg.evaluate(JS))
                out['%d_%s' % (w, st)] = d
            if errs:
                out['%d_errs' % w] = errs[:3]
            ctx.close()
        br.close()
    blob = json.dumps(out, ensure_ascii=False, indent=1)
    blob = blob.encode('utf-8', 'replace').decode('utf-8')
    pathlib.Path('/workspace/tmp/x185_axis.json').write_text(blob, encoding='utf-8')
    # 요약
    for w in (1280, 390):
        low = sum(len(out.get('%d_%s' % (w, s), {}).get('low', [])) for s in STATES)
        clip = sum(len(out.get('%d_%s' % (w, s), {}).get('clipped', [])) for s in STATES)
        print('== %d  대비 미달 %d · clip 잘림 %d' % (w, low, clip))
        seen = set()
        for s in STATES:
            d = out.get('%d_%s' % (w, s), {})
            for it in d.get('low', []):
                k = (it['cls'], it['t'][:12], it['cr'])
                if k in seen:
                    continue
                seen.add(k)
                print('   LOW', s, it['cls'], '|', it['t'], '|', it['cr'], it['fs'], it['fg'])
        for s in STATES:
            d = out.get('%d_%s' % (w, s), {})
            for it in d.get('clipped', [])[:6]:
                print('   CLIP', s, it['cls'], '|', it['t'], '|', it['sw'], it['cw'], it['sh'], it['ch'], it['ov'])
        hs = {}
        for s in STATES:
            for hd in out.get('%d_%s' % (w, s), {}).get('heads', []):
                hs.setdefault((hd['cls'] or hd['tag']), set()).add(hd['fs'])
        print('   HEADS', {k: sorted(v) for k, v in hs.items()})


if __name__ == '__main__':
    main()

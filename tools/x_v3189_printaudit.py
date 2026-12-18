#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""인쇄 모양 실측 — 흰 바탕에 밝은 글자·어두운 덩어리·고정 띠·넘침·쪽 수."""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
OUT = pathlib.Path('/workspace/screenshots/v3189')
OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'calendar', 'sites', 'plan', 'records', 'news', 'learn', 'catalog', 'manual', 'mysky']

JS = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? [+m[1], +m[2], +m[3], m[4] === undefined ? 1 : +m[4]] : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const shown = e => {
    const cs = getComputedStyle(e);
    if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) return false;
    const r = e.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  };
  let lightText = 0, darkBox = 0, samples = [], darkSamples = [];
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  vis.forEach(s => [...s.querySelectorAll('*')].forEach(e => {
    if (!shown(e)) return;
    const cs = getComputedStyle(e);
    const r = e.getBoundingClientRect();
    const bg = parse(cs.backgroundColor);
    if (bg && bg[3] > 0.5 && lum(bg) < 0.25 && r.width * r.height > 1500) {
      darkBox++;
      if (darkSamples.length < 5) darkSamples.push({c: (e.className || e.tagName).toString().slice(0, 30),
        w: Math.round(r.width), h: Math.round(r.height)});
    }
    if (e.children.length) return;
    const t = (e.innerText || '').trim();
    if (!t) return;
    /* 이모지만 있는 칸(📅·🏕️)은 글자색이 아니라 그림이라 셈에서 뺍니다 */
    if (!/[0-9A-Za-z가-힣]/.test(t)) return;
    const c = parse(cs.color);
    if (!c) return;
    if (lum(c) > 0.45 && !(bg && bg[3] > 0.5 && lum(bg) > 0.6)) {
      lightText++;
      if (samples.length < 5) samples.push({c: (e.className || e.tagName).toString().slice(0, 26), t: t.slice(0, 20)});
    }
  }));
  const tb = document.querySelector('.tabbar'), hd = document.querySelector('.site-header');
  return JSON.stringify({lightText, darkBox, samples, darkSamples,
    tabbar: !!(tb && shown(tb)), header: !!(hd && shown(hd)),
    over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)});
}"""


def main():
    tot = {'light': 0, 'dark': 0}
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        srv, base = (None, BASE)
        if BASE == 'local':
            srv, base = T.local_server()
        ctx, pg, errs = T.open_page(br, base, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1200)
        pg.emulate_media(media='print')
        pg.wait_for_timeout(400)
        for st in STATES:
            pg.evaluate("(s) => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(900)
            d = json.loads(pg.evaluate(JS))
            tot['light'] += d['lightText']
            tot['dark'] += d['darkBox']
            print('%-11s 밝은글자=%-3d 어두운덩어리=%-2d 탭바=%s 머리글=%s 넘침=%d %s' %
                  (st, d['lightText'], d['darkBox'], d['tabbar'], d['header'], d['over'],
                   json.dumps(d['samples'][:2], ensure_ascii=False)[:90]), flush=True)
            if st in ('today', 'calendar', 'plan'):
                pg.screenshot(path=str(OUT / ('%s_print_%s.png' % (TAG, st))), full_page=True)
        pg.evaluate("(s) => { location.hash = '#' + s; }", 'today')
        pg.wait_for_timeout(900)
        pdf = OUT / ('%s_print_today.pdf' % TAG)
        pg.pdf(path=str(pdf), format='A4', print_background=True)
        pages = len(re.findall(rb'/Type\s*/Page[^s]', pdf.read_bytes()))
        print('합계 밝은글자 %d · 어두운덩어리 %d · today 쪽수 %d' % (tot['light'], tot['dark'], pages))
        ctx.close()
        br.close()
        if srv:
            srv.shutdown()


main()

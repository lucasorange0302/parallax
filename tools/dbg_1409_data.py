#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14:00 — 데이터 정합성 훑기 (SKY_DATA.catalog·SPACE_CATALOG.items·명소·이벤트)"""
import json
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
JS = r"""() => {
  const D = window.SKY_DATA, C = window.SPACE_CATALOG;
  if (!D) return { err: 'no SKY_DATA' };
  const isNum = v => typeof v === 'number' && isFinite(v);
  const bad = [];
  (D.catalog || []).forEach(o => {
    const p = [];
    ['id','name','type','con','brief','detail','science','tips'].forEach(k => { if (!o[k]) p.push(k); });
    if (!isNum(o.mag)) p.push('mag=' + o.mag);
    if (!isNum(o.raH) || o.raH < 0 || o.raH > 24) p.push('raH=' + o.raH);
    if (!isNum(o.decD) || o.decD < -90 || o.decD > 90) p.push('decD=' + o.decD);
    if (!o.months || !o.months.length) p.push('months');
    if (p.length) bad.push({ id: o.id, name: o.name, p: p });
  });
  const textBad = [];
  const chk = (s, where) => { if (typeof s === 'string' && /undefined|NaN|\[object|null/.test(s)) textBad.push(where + ': ' + s.slice(0, 70)); };
  (D.catalog || []).forEach(o => { Object.keys(o).forEach(k => chk(o[k], o.id + '.' + k)); });
  (D.stars || []).forEach(o => Object.keys(o).forEach(k => chk(o[k], 'star.' + (o.name || '?') + '.' + k)));
  (D.constellations || []).forEach(o => Object.keys(o).forEach(k => chk(o[k], 'con.' + (o.name || '?') + '.' + k)));
  const ev = D.events || [];
  const evBad = ev.filter(e => !e.date || !e.name || !e.kind).map(e => e.name || e.date);
  const items = (C && C.items) || [];
  const catBad = [];
  let noKo = 0;
  items.forEach(o => {
    if (!o.ko) noKo++;
    const p = [];
    if (!o.i) p.push('i');
    if (!isNum(o.ra)) p.push('ra=' + o.ra);
    if (!isNum(o.dec)) p.push('dec=' + o.dec);
    if (o.mag != null && !isNum(o.mag)) p.push('mag=' + o.mag);
    if (p.length && catBad.length < 10) catBad.push({ i: o.i, ko: o.ko, p: p });
  });
  const sites = D.sites || [];
  const siteBad = sites.filter(s => !s.name || !/^https?:\/\//.test(s.url || '')).map(s => ({ n: s.name, u: s.url }));
  const dup = {};
  (D.catalog || []).forEach(o => { dup[o.name] = (dup[o.name] || 0) + 1; });
  return { catalog: (D.catalog || []).length, bad: bad.slice(0, 12), badCount: bad.length,
           textBad: textBad.slice(0, 12), textBadCount: textBad.length,
           stars: (D.stars || []).length, cons: (D.constellations || []).length,
           events: ev.length, evBad, sites: sites.length, siteBad,
           catN: items.length, catNoKo: noKo, catBad,
           dups: Object.keys(dup).filter(k => dup[k] > 1),
           glossary: (D.glossary || []).length, principles: (D.principles || []).length };
}"""

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True,
                         locale='ko-KR', timezone_id='Asia/Seoul', user_agent=(
        'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 '
        '(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'))
    ctx.add_init_script("try { localStorage.setItem('bw.welcome.seen','1'); } catch (e) {}")
    pg = ctx.new_page()
    pg.goto(BASE + '/mobile.html', wait_until='load')
    pg.wait_for_timeout(2500)
    open("/workspace/astronomy-site/tools/out/data1409.json","w",encoding="utf-8").write(json.dumps(pg.evaluate(JS), ensure_ascii=False))
    br.close()

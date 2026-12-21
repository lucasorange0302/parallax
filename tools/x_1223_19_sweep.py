#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.221 측정(v3.222 before) — 20화면 × 5기기 넘침·콘솔·깨진 그림·대비 + 외계행성 도감/검색 + 교육과정."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
TAG = sys.argv[2] if len(sys.argv) > 2 else ('local' if ARG == 'local' else 'before')
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')
OUT = pathlib.Path('/workspace/screenshots/v3223'); OUT.mkdir(parents=True, exist_ok=True)
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']
OVER = "() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)"
BROKEN = "() => [...document.querySelectorAll('img')].filter(i => i.complete && i.naturalWidth === 0 && i.getAttribute('src')).length"

CONTRAST = r"""() => {
  const parse = s => { const m = (s || '').match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)/);
    return m ? {r:+m[1], g:+m[2], b:+m[3], a: m[4] === undefined ? 1 : +m[4]} : null; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const mix = (fg, bg) => ({r: fg.r*fg.a + bg.r*(1-fg.a), g: fg.g*fg.a + bg.g*(1-fg.a), b: fg.b*fg.a + bg.b*(1-fg.a), a: 1});
  const ratio = (a,b) => { const l1=lum(a), l2=lum(b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };
  const bgOf = el => { let n = el, stack = []; while (n && n !== document.documentElement) {
      const c = parse(getComputedStyle(n).backgroundColor); if (c && c.a > 0.02) stack.push(c); if (c && c.a >= 0.99) break; n = n.parentElement; }
    stack.reverse(); let base = {r:6,g:8,b:14,a:1}; stack.forEach(c => { base = mix(c, base); }); return base; };
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden);
  const low = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    const t = (node.nodeValue || '').trim(); if (!t) continue;
    const el = node.parentElement; if (!el) continue;
    if (!vis.some(v => v.contains(el))) continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    if (el.closest('[hidden]')) continue;
    const fs = parseFloat(cs.fontSize), fw = parseInt(cs.fontWeight, 10) || 400;
    const col = parse(cs.color); if (!col) continue;
    const bg = bgOf(el); const fg = col.a < 1 ? mix(col, bg) : col;
    const cr = ratio(fg, bg);
    const large = fs >= 18.66 || (fs >= 14 && fw >= 700);
    const need = large ? 3.0 : 4.5;
    if (cr < need - 0.02) low.push({t: t.slice(0, 26), cr: +cr.toFixed(2), cls: (el.className || '').toString().slice(0, 30)});
  }
  return JSON.stringify(low);
}"""

out = {'base': BASE, 'sweep': {}, 'catalog': {}, 'learn': {}, 'contrast': {}, 'a11y': {}}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])

    # 1) 20화면 × 5기기 — 넘침·콘솔·깨진 그림
    for w, h, mob in [(360, 800, True), (390, 844, True), (768, 1024, False), (1024, 768, False), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1400)
        for st in STATES:
            errs.clear()
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news', 'catalog', 'learn') else 950)
            ov = pg.evaluate(OVER); brk = pg.evaluate(BROKEN)
            if ov or errs or brk:
                out['sweep'].setdefault('%dx%d' % (w, h), []).append({'st': st, 'over': ov, 'broken': brk, 'errs': errs[:1]})
        ctx.close()

    # 2) 도감 — 외계행성 카드·검색
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#catalog', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    out['catalog']['base'] = json.loads(pg.evaluate("""()=>JSON.stringify({rep:SKY_DATA.catalog.length,
      exo:SKY_DATA.catalog.filter(o=>o.group==='exo').length,
      count:document.getElementById('catalogCount').innerText, title:document.getElementById('c2total').title.slice(0,120)})"""))
    for q in ['케플러', 'Kepler', '케플러186f', '외계행성', '트라피스트', '케플러-186 f']:
        pg.evaluate("""(q)=>{ const i=document.getElementById('catalogSearch')||document.querySelector('#catalog input[type=search]'); i.value=q; i.dispatchEvent(new Event('input',{bubbles:true})); }""", q)
        pg.wait_for_timeout(850)
        out['catalog']['search_' + q] = json.loads(pg.evaluate("""()=>{ const cc=document.getElementById('catalogCount');
          const cards=[...document.querySelectorAll('#catalogGrid .obj-card')].slice(0,8).map(e=>({n:(e.querySelector('.obj-name')||{}).innerText||'', t:(e.querySelector('.type-tag')||{}).innerText||''}));
          return JSON.stringify({count: cc?cc.innerText:null, cards, over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }"""))
    pg.evaluate("""()=>{ const i=document.getElementById('catalogSearch')||document.querySelector('#catalog input[type=search]'); i.value=''; i.dispatchEvent(new Event('input',{bubbles:true})); }""")
    pg.wait_for_timeout(600)
    pg.evaluate("""()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.getAttribute('data-v')==='외계행성'); if(b) b.click(); }""")
    pg.wait_for_timeout(850)
    out['catalog']['exo_filter'] = json.loads(pg.evaluate("""()=>JSON.stringify({count:document.getElementById('catalogCount').innerText,
      cards:[...document.querySelectorAll('#catalogGrid .obj-card')].slice(0,10).map(e=>({n:(e.querySelector('.obj-name')||{}).innerText||'', meta:(e.querySelector('.obj-meta')||{}).innerText||''})),
      over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)})"""))
    pg.evaluate("()=>{ const c=document.querySelector('#catalogGrid .obj-card'); if(c) c.click(); }")
    pg.wait_for_timeout(900)
    out['catalog']['modal'] = json.loads(pg.evaluate("""()=>{ const m=document.getElementById('modal'); const b=document.getElementById('modalBody');
      const labs=[...b.querySelectorAll('.md-stat > span')].map(e=>e.innerText.trim());
      const vals=[...b.querySelectorAll('.md-stat > strong')].map(e=>e.innerText.trim());
      return JSON.stringify({open: m && !m.hidden, title:(document.getElementById('modalTitle')||{}).innerText,
        stats: labs.map((l,i)=>l+'='+(vals[i]||'')).slice(0,18), len:(b.innerText||'').length,
        over: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth)}); }"""))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    out['catalog']['errs'] = errs[:3]
    ctx.close()

    # 3) 교육과정 — 단계별 단원 수·펼친 글자 수
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1200)
    pg.evaluate("()=>{ const t=document.getElementById('learnTab-curriculum'); if(t) t.click(); }"); pg.wait_for_timeout(1100)
    tot = {'units': 0, 'chars': 0, 'detail': 0, 'table': 0, 'exam': 0, 'by': {}}
    for lv in ['elementary', 'middle', 'high', 'fusion', 'college']:
        d = json.loads(pg.evaluate("""(lv)=>new Promise(res=>{ const b=document.querySelector('.learn-level[data-level="'+lv+'"]'); if(!b) return res('{}'); b.click();
          setTimeout(()=>{ const units=[...document.querySelectorAll('#learnUnits .learn-unit')];
            units.forEach(u=>{ const h=u.querySelector('.learn-unit-head'); if(h.getAttribute('aria-expanded')!=='true') h.click(); });
            setTimeout(()=>{ const arr=units.map(u=>{ const body=u.querySelector('.learn-unit-body'); return {t:u.querySelector('.lu-title').innerText, n:body.innerText.replace(/\\s+/g,'').length,
              detail:body.querySelectorAll('.lux-deep').length, table:body.querySelectorAll('.lux-table').length, exam:body.querySelectorAll('.lu-exam').length, figs:body.querySelectorAll('.lu-figs').length}; });
              const ov=Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth);
              res(JSON.stringify({n:units.length, chars:arr.reduce((a,x)=>a+x.n,0), detail:arr.reduce((a,x)=>a+x.detail,0), table:arr.reduce((a,x)=>a+x.table,0), exam:arr.reduce((a,x)=>a+x.exam,0), figs:arr.reduce((a,x)=>a+x.figs,0), over:ov, units:arr})); }, 420); }, 420); })""", lv))
        tot['by'][lv] = {'units': d.get('n', 0), 'chars': d.get('chars', 0), 'detail': d.get('detail', 0), 'table': d.get('table', 0), 'exam': d.get('exam', 0), 'over': d.get('over', 0)}
        tot['units'] += d.get('n', 0); tot['chars'] += d.get('chars', 0); tot['detail'] += d.get('detail', 0); tot['table'] += d.get('table', 0); tot['exam'] += d.get('exam', 0)
    out['learn'] = tot
    out['learn']['errs'] = errs[:3]
    ctx.close()

    # 4) 대비 (390, 일반·레드라이트) — 도감 외계행성·학습관 포함
    for red in (False, True):
        init = "try{localStorage.setItem('ob.red','1');}catch(e){}" if red else ""
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True, init_extra=init)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1500)
        lows = {}
        for st in ['catalog', 'learn', 'today', 'live', 'calendar', 'manual']:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(850 if st not in ('live', 'catalog', 'learn') else 1050)
            if st == 'catalog':
                pg.evaluate("()=>{ const b=[...document.querySelectorAll('#typeFilters .chip')].find(x=>x.getAttribute('data-v')==='외계행성'); if(b) b.click(); }")
                pg.wait_for_timeout(800)
            if st == 'learn':
                pg.evaluate("()=>{ const h=document.querySelector('.learn-unit-head'); if(h && h.getAttribute('aria-expanded')!=='true') h.click(); }")
                pg.wait_for_timeout(600)
            lows[st] = json.loads(pg.evaluate(CONTRAST))
        out['contrast']['red' if red else 'normal'] = {k: len(v) for k, v in lows.items()}
        out['contrast']['items_' + ('red' if red else 'normal')] = {k: v[:4] for k, v in lows.items() if v}
        ctx.close()

    # 5) 지켜진 ARIA (학습관 단원 5→새 단계 모두, 도감 별자리)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#learn', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1200)
    pg.evaluate("()=>{ const t=document.getElementById('learnTab-curriculum'); if(t) t.click(); }"); pg.wait_for_timeout(1000)
    out['a11y']['learn_units'] = json.loads(pg.evaluate("""()=>{ const hs=[...document.querySelectorAll('.learn-unit-head')]; return JSON.stringify(hs.map(h=>{ const b=document.getElementById(h.getAttribute('aria-controls')); return [h.id||'', b?b.getAttribute('role'):null, b?b.getAttribute('aria-labelledby'):null]; })); }"""))
    ctx.close()
    br.close()
if SRV: SRV.shutdown()
(OUT / ('measure_%s.json' % TAG)).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
print('===', TAG, BASE)
print('sweep issues:', json.dumps(out['sweep'], ensure_ascii=False)[:500] or 'none')
print('catalog base:', json.dumps(out['catalog'].get('base'), ensure_ascii=False))
for k in ['search_케플러', 'search_Kepler', 'search_케플러186f', 'search_외계행성', 'exo_filter']:
    v = out['catalog'].get(k, {})
    print(k, '|', v.get('count'), '|', [c.get('n') for c in v.get('cards', [])][:6], '| over', v.get('over'))
m = out['catalog'].get('modal', {})
print('modal:', m.get('title'), '| open', m.get('open'), '| len', m.get('len'), '| over', m.get('over'))
print('  stats:', m.get('stats'))
print('learn totals:', out['learn']['units'], 'units', out['learn']['chars'], 'chars', 'detail', out['learn']['detail'], 'table', out['learn']['table'], 'exam', out['learn']['exam'])
print('learn by:', json.dumps(out['learn']['by'], ensure_ascii=False))
print('contrast:', json.dumps(out['contrast']['normal'], ensure_ascii=False), json.dumps(out['contrast']['red'], ensure_ascii=False))
print('contrast items:', json.dumps(out['contrast']['items_normal'], ensure_ascii=False)[:400], json.dumps(out['contrast']['items_red'], ensure_ascii=False)[:400])
print('a11y learn units:', len(out['a11y']['learn_units']), 'bad', [x for x in out['a11y']['learn_units'] if x[1] != 'region' or x[2] != x[0]][:3])

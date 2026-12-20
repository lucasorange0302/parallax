#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.210 before/after 실측 — 머리말 겹침 · 칩 aria-pressed · 결과 수 aria-live · 전환 없는 조작 · 문구 길이."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
TAG = sys.argv[2] if len(sys.argv) > 2 else 'before'
if BASE == 'local':
    _SRV, BASE = T.local_server()
OUT = pathlib.Path('/workspace/screenshots/v3210'); OUT.mkdir(parents=True, exist_ok=True)
res = {'base': BASE, 'tag': TAG}

HEAD = r"""() => {
  const de = document.documentElement;
  const hdr = document.querySelector('.site-header');
  const nav = document.getElementById('mainNav');
  const rect = el => { const r = el.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)]; };
  const out = {layout: de.getAttribute('data-layout'), header: hdr ? rect(hdr) : null, headerH: hdr ? Math.round(hdr.getBoundingClientRect().height) : null,
    nav: nav ? {r: rect(nav), sw: nav.scrollWidth, cw: nav.clientWidth} : null, overlap: [], navLinks: []};
  if (nav) nav.querySelectorAll('a, button').forEach(a => {
    const ra = a.getBoundingClientRect(); if (ra.width < 2 || ra.height < 2) return;
    const cx = Math.round(ra.left + ra.width/2), cy = Math.round(ra.top + ra.height/2);
    const top = document.elementFromPoint(cx, cy);
    out.navLinks.push({t:(a.innerText||'').trim().slice(0,10), r: rect(a), hit: top ? (top === a || a.contains(top) ? 'self' : (top.id || top.className || top.tagName).toString().slice(0,22)) : null});
    [...document.querySelectorAll('.site-header button, .site-header a, .site-header select, .site-header input')].forEach(b => {
      if (b === a || b.closest('#mainNav') || a.contains(b) || b.contains(a)) return;
      const rb = b.getBoundingClientRect(); if (rb.width < 2 || rb.height < 2) return;
      const ox = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left);
      const oy = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top);
      if (ox > 1 && oy > 1) out.overlap.push({nav:(a.innerText||'').trim().slice(0,10), tool:(b.id||b.className||'').toString().slice(0,24), ox: Math.round(ox), oy: Math.round(oy)});
    });
  });
  const side = document.querySelector('.app-side');
  if (side) { const cs = getComputedStyle(side); const r = side.getBoundingClientRect(); out.side = {disp: cs.display, top: cs.top, h: Math.round(r.height), stickyTop: cs.top, sp: getComputedStyle(de).scrollPaddingTop}; }
  return JSON.stringify(out);
}"""

CHIPS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify([]);
  const out = [];
  vis.querySelectorAll('.chip, .qa-btn, .seg-btn').forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 8 || r.height < 8) return;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (el.getAttribute('role') === 'tab' || el.getAttribute('role') === 'radio' || el.getAttribute('role') === 'checkbox') return;
    const grp = el.parentElement ? (el.parentElement.id || el.parentElement.className || el.parentElement.tagName).toString().slice(0,26) : '';
    out.push({grp: grp, t: (el.innerText||'').trim().replace(/\s+/g,' ').slice(0,14), pressed: el.getAttribute('aria-pressed'), active: el.classList.contains('is-active')});
  });
  return JSON.stringify(out);
}"""

TRANS = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return JSON.stringify({n: 0, no: []});
  let n = 0; const no = [];
  vis.querySelectorAll('button, a.btn, [role=button]').forEach(el => {
    if (el.closest('[hidden]')) return;
    if (el.closest('svg') || el.tagName.toLowerCase() === 'svg') return;
    const r = el.getBoundingClientRect(); if (r.width < 8 || r.height < 8) return;
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') return;
    n++;
    const durs = cs.transitionDuration.split(',').map(parseFloat);
    if (durs.every(d => d === 0)) no.push(((el.id ? '#' + el.id : '') + '.' + (el.className||'').toString().split(/\s+/)[0] + ' <' + (el.innerText||'').trim().replace(/\s+/g,' ').slice(0,12) + '>').slice(0,60));
  });
  return JSON.stringify({n: n, no: no});
}"""

TEXTS = [('skc-hint', '.skc-hint'), ('sa-note', '.sa-note'), ('news-sub-note', '.news-sub-note'),
         ('hourly-foot', '#hourlyPanel .panel-foot, .panel-foot'), ('ms-note', '.ms-note'),
         ('dday-foot', '.dday-panel .panel-foot'), ('guide-foot', '#guide .panel-foot')]

with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])

    # ---------- 1. header across widths
    hdr = {}
    for w in (1000, 1024, 1100, 1140, 1160, 1180, 1280):
        ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(w, 800), mobile=False)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1300)
        hdr[str(w)] = json.loads(pg.evaluate(HEAD))
        print('HEAD %d (%s) headerH=%s nav %s/%s overlap=%d' % (w, hdr[str(w)]['layout'], hdr[str(w)]['headerH'], hdr[str(w)]['nav']['sw'] if hdr[str(w)]['nav'] else '-', hdr[str(w)]['nav']['cw'] if hdr[str(w)]['nav'] else '-', len(hdr[str(w)]['overlap'])), flush=True)
        ctx.close()
    res['header'] = hdr

    # 1024 클릭 시험 — 도감 누르기
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1024, 768), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1400)
    clickres = pg.evaluate("""() => { const a=[...document.querySelectorAll('#mainNav .nav-link')].find(x=>x.textContent.trim()==='도감');
      if(!a) return null; const r=a.getBoundingClientRect(); const cx=r.left+r.width/2, cy=r.top+r.height/2; const top=document.elementFromPoint(cx,cy);
      return {top: top ? (top.id || top.className || top.tagName).toString().slice(0,24) : null, same: top===a||a.contains(top)}; }""")
    try:
        pg.mouse.click(1024 - 0, 0)
    except Exception:
        pass
    pg.locator('#mainNav .nav-link').first.wait_for(timeout=2000)
    # 실제로 클릭 — 도감
    box = pg.evaluate("""() => { const a=[...document.querySelectorAll('#mainNav .nav-link')].find(x=>x.textContent.trim()==='도감'); const r=a.getBoundingClientRect(); return [r.left+r.width/2, r.top+r.height/2]; }""")
    pg.mouse.click(box[0], box[1]); pg.wait_for_timeout(700)
    after_hash = pg.evaluate("location.hash")
    res['click1024'] = {'hit': clickres, 'hashAfter': after_hash}
    print('CLICK1024', clickres, 'hash', after_hash, flush=True)
    ctx.close()

    # ---------- 2. chips, transitions, text, counts
    views = ['catalog', 'calendar', 'sites', 'board', 'mysky', 'glossary', 'news', 'spacearchive', 'today', 'lab']
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    chips = {}
    for st in views:
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st)
        pg.wait_for_timeout(850 if st not in ('news',) else 1500)
        rows = json.loads(pg.evaluate(CHIPS))
        if rows: chips[st] = rows
    res['chips390'] = chips
    tot = sum(len(v) for v in chips.values()); withp = sum(1 for v in chips.values() for x in v if x['pressed'] in ('true', 'false'))
    print('CHIPS 390 groups=%d chips=%d aria-pressed=%d' % (len(chips), tot, withp), flush=True)
    for st, rows in chips.items():
        bad = [x for x in rows if x['pressed'] not in ('true', 'false')]
        print('  ', st, len(rows), 'noPressed', len(bad), 'groups', sorted(set(x['grp'] for x in rows))[:4], flush=True)

    # live toggle buttons (ltcPresets/ltcSpeeds)
    pg.evaluate("()=>{ location.hash='#live'; }"); pg.wait_for_timeout(1200)
    pg.evaluate("()=>{ const b=document.getElementById('liveTimeBtn'); if(b) b.click(); }"); pg.wait_for_timeout(400)
    ltc = pg.evaluate("""()=>[...document.querySelectorAll('#ltcPresets [data-ltc], #ltcSpeeds [data-speed]')].map(b=>({t:b.innerText.trim(), p:b.getAttribute('aria-pressed'), a:b.classList.contains('is-active')}))""")
    res['ltc'] = ltc
    print('LTC', len(ltc), 'pressed', sum(1 for x in ltc if x['p'] in ('true','false')), flush=True)
    ctx.close()

    # 1280 transitions across views
    ctx, pg, errs = T.open_page(br, BASE, 'desktop.html', '#today', viewport=(1280, 800), mobile=False)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1600)
    t1280 = {}
    for st in ['today', 'calendar', 'sites', 'learn', 'records', 'live', 'lab']:
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st)
        pg.wait_for_timeout(900 if st not in ('live',) else 1300)
        d = json.loads(pg.evaluate(TRANS))
        t1280[st] = d
        print('TRANS1280 %-8s total %3d  none %3d  e.g. %s' % (st, d['n'], len(d['no']), '; '.join(d['no'][:3])), flush=True)
    res['trans1280'] = t1280
    ctx.close()

    # counts aria-live + texts (390)
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1500)
    counts = {}
    for st, sel in [('catalog', '#catalogCount'), ('sites', '#siteCount'), ('mysky', '#msCount'), ('glossary', '#glossCount'), ('spacearchive', '#saCount')]:
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st); pg.wait_for_timeout(900)
        counts[st] = pg.evaluate("(s)=>{ const e=document.querySelector(s); return e ? {live:e.getAttribute('aria-live'), role:e.getAttribute('role'), t:e.textContent.trim().slice(0,24)} : null; }", sel)
    res['counts'] = counts
    print('COUNTS', json.dumps(counts, ensure_ascii=False), flush=True)

    texts = {}
    def grab(st, js):
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st); pg.wait_for_timeout(900)
        return pg.evaluate(js)
    texts['skc-hint'] = grab('calendar', "()=>{const e=document.querySelector('.skc-hint'); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    texts['sa-note'] = grab('spacearchive', "()=>{const e=document.querySelector('.sa-note'); return e? e.innerText.replace(/\\s+/g,' ').trim().replace(/ ?출처·라이선스 전체$/,''):null;}")
    texts['news-sub-note'] = grab('news', "()=>{const e=document.querySelector('.news-sub-note'); return e? e.innerText.replace(/\\s+/g,' ').trim().replace(/ ?출처·라이선스 전체$/,''):null;}")
    texts['hourly-foot'] = grab('today', "()=>{const e=[...document.querySelectorAll('#today .panel-foot')].find(x=>x.innerText.includes('출 = 뜨는 시각')); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    texts['ms-note'] = grab('mysky', "()=>{const e=document.querySelector('.ms-note'); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    texts['mp-note'] = grab('mypage', "()=>{const e=document.querySelector('.mp-note'); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    texts['dday-foot'] = grab('today', "()=>{const e=[...document.querySelectorAll('#today .panel-foot')].find(x=>x.innerText.includes('그날 밤 하늘로')); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    texts['sa-sub'] = grab('spacearchive', "()=>{const e=document.querySelector('#spacearchive .section-sub'); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    texts['guide-foot'] = grab('guide', "()=>{const e=[...document.querySelectorAll('#guide .panel-foot')].find(x=>x.innerText.includes('남중 최고 고도')); return e? e.innerText.replace(/\\s+/g,' ').trim():null;}")
    res['texts'] = {k: (len(v) if v else None) for k, v in texts.items()}
    res['textBodies'] = texts
    print('TEXTS', json.dumps(res['texts'], ensure_ascii=False), 'TOTAL', sum(v for v in res['texts'].values() if v), flush=True)
    ctx.close()
    br.close()

(OUT / ('measure_%s.json' % TAG)).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
print('DONE', TAG, flush=True)

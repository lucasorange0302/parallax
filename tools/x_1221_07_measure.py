#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.218 측정 — 머리말·남은 버튼 44px · 장비 탭 ARIA · 숫자 정렬(tabular-nums) · 목록 페이드. (로컬/실서버 공용)"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

ARG = sys.argv[1] if len(sys.argv) > 1 else 'local'
SRV = None
if ARG == 'local':
    SRV, BASE = T.local_server()
else:
    BASE = ARG.rstrip('/')

CHROME = r"""() => {
  const out = [];
  document.querySelectorAll('header *, #tabBar *, #toTop, .app-side *, .more-menu *').forEach(el => {
    if (el.closest('[hidden]')) return;
    if (el.closest('.skip-link')) return;
    if (!el.matches('button, a[href], [role=button], summary, input, select, [tabindex]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    if (r.height >= 43.5 && r.width >= 43.5) return;
    let op = 1, n = el; while (n && n !== document.body) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) return;
    out.push({cls: (el.className || '').toString().slice(0, 34), id: el.id || '', w: Math.round(r.width), h: Math.round(r.height), t: (el.innerText || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 16)});
  });
  return JSON.stringify(out);
}"""

BODY = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const DELIB = /(^|\s)(term|inline-link|cc-sc|lf-tick|live-chip|live-deep-chip|skc-day|field-time)(\s|$)/;
  const out = [];
  vis.querySelectorAll('button, a[href], [role=button], summary').forEach(el => {
    if (el.closest('[hidden]') || el.closest('.field-time')) return;
    if (el.matches('a.src-link')) return;   // 문장 속 출처 링크(30px, v3.182 유지)
    if (el.tagName === 'A' && !(el.className || '').toString().trim()) return;   // 문장 속 글자 링크
    const cls = (el.className || '').toString();
    if (DELIB.test(cls) || el.classList.contains('cc-sc') || el.classList.contains('lf-tick') || el.classList.contains('live-chip') || el.classList.contains('live-deep-chip') || el.classList.contains('skc-day') || el.classList.contains('inline-link') || el.classList.contains('term')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') return;
    let op = 1, n = el; while (n && n !== document.body) { op *= +getComputedStyle(n).opacity || 1; n = n.parentElement; }
    if (op < 0.05) return;
    if (r.height >= 43.5 && r.width >= 43.5) return;
    out.push({cls: cls.slice(0, 36), id: el.id || '', w: Math.round(r.width), h: Math.round(r.height), t: (el.innerText || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 16)});
  });
  return JSON.stringify(out);
}"""

BOX = r"""(sels) => { const out = {}; for (const s of sels) { const els = [...document.querySelectorAll(s)].filter(e => { if (e.closest('[hidden]')) return false; const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false; const cs = getComputedStyle(e); return cs.display !== 'none' && cs.visibility !== 'hidden'; });
  out[s] = els.slice(0, 3).map(e => { const r = e.getBoundingClientRect(); return [Math.round(r.width * 10) / 10, Math.round(r.height * 10) / 10]; }); } return JSON.stringify(out); }"""

STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices', 'lab', 'manual', 'mypage']
out = {'base': BASE, 'chrome': {}, 'body': {}, 'targets': {}, 'aria': {}, 'tabular': {}, 'anim': {}}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob, dev in [(360, 800, True, '360'), (390, 844, True, '390'), (768, 1024, False, '768'), (1024, 768, False, '1024'), (1280, 800, False, '1280')]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.wait_for_timeout(1600)
        # 크롬(머리말·탭바·메뉴)
        ch = json.loads(pg.evaluate(CHROME))
        try:
            pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }"); pg.wait_for_timeout(500)
            seen = {(x['cls'], x['id'], x['t']) for x in ch}
            for x in json.loads(pg.evaluate(CHROME)):
                if (x['cls'], x['id'], x['t']) not in seen: ch.append(x)
            pg.evaluate("()=>{ const b=document.getElementById('btnMore'); if(b) b.click(); }"); pg.wait_for_timeout(250)
        except Exception: pass
        agg = {}
        for x in ch:
            k = (x['cls'], x['id'], x['t'][:12])
            if k not in agg: agg[k] = x
        out['chrome'][dev] = list(agg.values())
        # 본문 남은 작은 버튼
        bagg = {}
        for st in STATES:
            pg.evaluate("(s)=>{ location.hash='#'+s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(620 if st not in ('live', 'sites', 'news', 'spacearchive') else 1050)
            if st == 'live':
                pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(420)
            for x in json.loads(pg.evaluate(BODY)):
                k = (x['cls'], x['id'], x['t'][:10])
                if k not in bagg: bagg[k] = {**x, 'st': [st]}
                elif st not in bagg[k]['st']: bagg[k]['st'].append(st)
            if st == 'live':
                pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(180)
        out['body'][dev] = list(bagg.values())
        # 대표 조작들의 크기
        pg.evaluate("()=>{ location.hash='#today'; window.scrollTo(0,0); }"); pg.wait_for_timeout(900)
        t = {}
        t.update(json.loads(pg.evaluate(BOX, ['.brand', '.nav-link', '.icon-btn', '#fsDown', '#fsUp', '#deepExtBtn', '#btnRed', '#btnShareTop', '#btnMore',
                                              '.btn', '#btnGeo', '.btn-primary', '#btnPrintPlan', '.chip', '#btnNow'])))
        pg.evaluate("()=>{ location.hash='#learn'; }"); pg.wait_for_timeout(850)
        t.update(json.loads(pg.evaluate(BOX, ['.lu-fonts button', '.chip'])))
        pg.evaluate("()=>{ location.hash='#catalog'; }"); pg.wait_for_timeout(1000)
        t.update(json.loads(pg.evaluate(BOX, ['button.src-link', '#tabObjects'])))
        pg.evaluate("()=>{ location.hash='#live'; window.scrollTo(0,0); }"); pg.wait_for_timeout(1500)
        t.update(json.loads(pg.evaluate(BOX, ['.lq-btn', '.live-zbtn', '.tm-chip', '.iv-item', '.lc-name', '.live-chip'])))
        pg.evaluate("()=>{ const b=document.getElementById('liveToolsBtn'); if(b) b.click(); }"); pg.wait_for_timeout(500)
        t.update(json.loads(pg.evaluate(BOX, ['.sens-btn', '.lc-close', '.btn'])))
        out['targets'][dev] = t
        ctx.close()

    # ARIA · 탭 전환 · 페이드 · tabular — 390
    ctx, pg, errs = T.open_page(br, BASE, 'mobile.html', '#today', viewport=(390, 844), mobile=True)
    pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
    pg.wait_for_timeout(1700)
    a1 = json.loads(pg.evaluate("""()=>{ const tl=document.getElementById('tierTabs'); const tabs=[...document.querySelectorAll('#tierTabs .tier-tab')]; const box=document.getElementById('tonightTargets');
      return JSON.stringify({tablistRole:tl.getAttribute('role'), tablistLabel:tl.getAttribute('aria-label'), n:tabs.length,
        tabs:tabs.map(t=>({id:t.id, role:t.getAttribute('role'), c:t.getAttribute('aria-controls'), sel:t.getAttribute('aria-selected'), ti:t.getAttribute('tabindex')})),
        box:{role:box.getAttribute('role'), lb:box.getAttribute('aria-labelledby')}}); }"""))
    pg.evaluate("()=>{ const t=document.querySelectorAll('#tierTabs .tier-tab'); if(t[1]) t[1].click(); }")
    pg.wait_for_timeout(40)
    an1 = pg.evaluate("()=>{ const b=document.getElementById('tonightTargets'); const f=b.firstElementChild; const cs=f?getComputedStyle(f):null; return {anim: cs? cs.animationName+' '+cs.animationDuration : null, n:b.children.length}; }")
    pg.wait_for_timeout(450)
    a2 = json.loads(pg.evaluate("""()=>{ const tabs=[...document.querySelectorAll('#tierTabs .tier-tab')]; const box=document.getElementById('tonightTargets');
      return JSON.stringify({tabs:tabs.map(t=>({id:t.id, c:t.getAttribute('aria-controls'), sel:t.getAttribute('aria-selected'), ti:t.getAttribute('tabindex')})), lb:box.getAttribute('aria-labelledby'), role:box.getAttribute('role')}); }"""))
    # 키보드 → : 쌍안경 탭 초점 후 ArrowRight → 다음 탭(망원경)
    has2 = pg.evaluate("()=>!!document.getElementById('tierTab-2')")
    if has2:
        pg.evaluate("()=>{ document.getElementById('tierTab-2').focus(); }")
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(420)
        a3 = json.loads(pg.evaluate("""()=>{ const a=document.activeElement; const box=document.getElementById('tonightTargets'); const on=document.querySelector('#tierTabs .tier-tab.is-active');
          return JSON.stringify({active:a.id, sel:a.getAttribute('aria-selected'), lb:box.getAttribute('aria-labelledby'), on:on.id, tabSel:on.getAttribute('aria-selected')}); }"""))
    else:
        tabs = pg.evaluate("()=>[...document.querySelectorAll('#tierTabs .tier-tab')].map(t=>t.id||'(no id)')")
        pg.evaluate("()=>{ const t=document.querySelectorAll('#tierTabs .tier-tab'); if(t[1]){ t[1].setAttribute('data-kp','1'); t[1].focus(); } }")
        pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(420)
        a3 = {'no_ids': tabs, 'active': pg.evaluate("()=>{ const a=document.activeElement; return {id:a.id||'', t:(a.innerText||'').trim(), cls:(a.className||'').toString()}; }"), 'lb': pg.evaluate("()=>{ const b=document.getElementById('tonightTargets'); return [b.getAttribute('role'), b.getAttribute('aria-labelledby')]; }")}
    out['aria'] = {'init': a1, 'after_click': a2, 'after_arrow': a3}

    # tabular-nums
    tab = {}
    for st, sels in [('spacearchive', ['.sa-meta']), ('live', ['.lq-btn.lq-time', '.iv-item', '.tm-chip']), ('catalog', ['.cat-tab', '.cat2-badge']),
                     ('learn', ['.lu-num', '.lu-badge']), ('sites', ['.bortle-chip']), ('today', ['.target-item', '.hour-obj']), ('calendar', ['.skc-day']), ('plan', ['.mini-btn, .btn'])]:
        pg.evaluate("(s)=>{ location.hash='#'+s; }", st); pg.wait_for_timeout(950 if st not in ('spacearchive',) else 1400)
        r = json.loads(pg.evaluate("""(sels)=>{ const vis=[...document.querySelectorAll('section[data-view]')].filter(s=>!s.hidden)[0]; const o={};
          for (const s of sels){ const e=[...vis.querySelectorAll(s)].find(x=>!x.closest('[hidden]')&&x.getBoundingClientRect().width>2); if(!e) continue; o[s]=getComputedStyle(e).fontVariantNumeric; } return JSON.stringify(o); }""", sels))
        tab.update(r)
    out['tabular'] = tab

    # 마이페이지 탭 전환 페이드
    pg.evaluate("()=>{ location.hash='#mypage'; }"); pg.wait_for_timeout(1000)
    pg.evaluate("()=>{ const b=document.querySelector('[data-mp-tab=\"photos\"]'); if(b) b.click(); }")
    pg.wait_for_timeout(40)
    an2 = pg.evaluate("()=>{ const l=document.getElementById('mpList'); const f=l.firstElementChild; if(!f) return null; const cs=getComputedStyle(f); return {tag:f.tagName, cls:(f.className||'').slice(0,24), anim:cs.animationName+' '+cs.animationDuration}; }")
    out['anim'] = {'tonight': an1, 'mpList': an2}
    ctx.close()
    br.close()

pathlib.Path('/workspace/tools-out/v3218/measure_%s.json' % ('local' if ARG == 'local' else 'remote')).write_text(json.dumps(out, ensure_ascii=True, indent=1), encoding='utf-8')
import sys as _s
def _p(x): _s.stdout.write(x.encode('utf-8', 'replace').decode('utf-8') + '\n')
for dev in ('360', '390', '768', '1024', '1280'):
    _p('CHROME %s small: %d %s' % (dev, len(out['chrome'][dev]), json.dumps([(x['cls'][:16], x['w'], x['h']) for x in out['chrome'][dev]], ensure_ascii=False)[:300]))
    bd = out['body'][dev]
    _p('BODY   %s small: %d %s' % (dev, len(bd), json.dumps([(x['cls'][:18], x['w'], x['h'], x['t'][:8], ','.join(x['st'][:2])) for x in bd], ensure_ascii=False)[:520]))
_p('TARGETS 390 ' + json.dumps(out['targets']['390'], ensure_ascii=False)[:1500])
_p('TARGETS 1280 ' + json.dumps(out['targets']['1280'], ensure_ascii=False)[:1500])
_p('TARGETS 768 ' + json.dumps(out['targets']['768'], ensure_ascii=False)[:1000])
_p('ARIA init ' + json.dumps(out['aria']['init'], ensure_ascii=False)[:500])
_p('ARIA click ' + json.dumps(out['aria']['after_click'], ensure_ascii=False)[:400])
_p('ARIA arrow ' + json.dumps(out['aria']['after_arrow'], ensure_ascii=False))
_p('TABULAR ' + json.dumps(out['tabular'], ensure_ascii=False))
_p('ANIM ' + json.dumps(out['anim'], ensure_ascii=False))
if SRV: SRV.shutdown()

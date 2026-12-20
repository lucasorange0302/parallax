#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.205 사전 점검 프로브 — v3.204 실서버.
A. 실제 누름 높이(elementFromPoint) < 24px 인 조작
B. 포인터 전용(클릭 핸들러·cursor:pointer) 인데 키보드로 닿지 않는 것
C. 잘림(scrollHeight/clientHeight), 넘침, 접근 이름 없는 조작·이미지
D. 문구 이상(이중 공백·단위·표기)
E. 텍스트 겹침 후보
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app').rstrip('/')
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

HIT = r"""(filter) => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const out = [];
  const seen = new Set();
  const sels = 'button, a[href], input:not([type=hidden]), select, textarea, summary, [role=button], [tabindex="0"]';
  vis.querySelectorAll(sels).forEach(el => {
    if (el.closest('[hidden]')) return;
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') return;
    if (el.disabled) return;
    // 24px 이상이면 기준 통과 — 실제 높이가 24 미만일 수 있는 것만 훑는다
    // 체크박스/라디오는 label 포함 누름 면으로 잰다
    let target = el;
    if (el.matches('input[type=checkbox], input[type=radio]')) {
      target = el.closest('label') || el;
    }
    const key = target;
    if (seen.has(key)) return; seen.add(key);
    const tr = target.getBoundingClientRect();
    target.scrollIntoView({block: 'center', behavior: 'instant'});
    const rr = target.getBoundingClientRect();
    const cx = rr.left + rr.width / 2;
    let top = rr.top + rr.height / 2, bot = top;
    const okp = x => !!x && (x === el || el.contains(x) || x === target || target.contains(x) ||
                             (el.matches('input') && x && x.closest && x.closest('label') === el.closest('label')));
    for (let y = rr.top + rr.height / 2 - 0.5; y > rr.top - 24; y -= 0.5) { if (okp(document.elementFromPoint(cx, y))) top = y; else break; }
    for (let y = rr.top + rr.height / 2 + 0.5; y < rr.bottom + 24; y += 0.5) { if (okp(document.elementFromPoint(cx, y))) bot = y; else break; }
    const hitH = Math.round(bot - top);
    const effH = Math.round(rr.height);
    if (hitH < 24 || rr.width < 24) {
      out.push({tag: el.tagName, id: el.id, cls: (el.className || '').toString().slice(0, 36),
                w: Math.round(rr.width), h: Math.round(rr.height), hitH,
                t: (el.innerText || el.getAttribute('aria-label') || el.getAttribute('placeholder') || el.getAttribute('title') || '').trim().replace(/\s+/g, ' ').slice(0, 26),
                disp: cs.display, pe: cs.pointerEvents});
    }
  });
  return JSON.stringify(out);
}"""

PTR = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const out = [];
  vis.querySelectorAll('*').forEach(el => {
    if (el.closest('[hidden]') || el.closest('svg') || el.closest('script') || el.closest('style')) return;
    const cs = getComputedStyle(el);
    if (cs.cursor !== 'pointer') return;
    if (el.matches('button, a[href], input, select, textarea, summary, [role=button], [tabindex], [role=tab], [role=link]')) return;
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return;
    const t = (el.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 30);
    out.push({tag: el.tagName, cls: (el.className || '').toString().slice(0, 34), w: Math.round(r.width), h: Math.round(r.height), t});
  });
  // 중복 제거(조상-자손 같은 클래스)
  const m = new Map(); out.forEach(x => { const k = x.cls + '|' + x.t; if (!m.has(k)) m.set(k, x); });
  return JSON.stringify([...m.values()].slice(0, 30));
}"""

CLIP = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '{}';
  const out = {clip:[], noalt:[], noName:[], unlabeled:[]};
  vis.querySelectorAll('*').forEach(el => {
    if (el.closest('[hidden]') || el.closest('svg')) return;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) return;
    if (el.children.length === 0 && (el.innerText || '').trim()) {
      if ((cs.overflowY === 'hidden' || cs.overflowY === 'clip' || cs.overflow === 'hidden' || cs.overflow === 'clip') && el.scrollHeight > el.clientHeight + 1)
        out.clip.push({cls: (el.className || el.tagName).toString().slice(0,30), t: el.innerText.trim().slice(0,24), sh: el.scrollHeight, ch: el.clientHeight});
    }
    if (el.matches('img') && !el.hasAttribute('alt')) out.noalt.push((el.getAttribute('src')||'').slice(0,50));
    if (el.matches('button, a[href], [role=button]')) {
      const nm = ((el.innerText || '') + ' ' + (el.getAttribute('aria-label') || '') + ' ' + (el.getAttribute('title') || '')).trim();
      if (!nm) out.noName.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,30), id: el.id});
    }
    if (el.matches('input:not([type=hidden]):not([type=checkbox]):not([type=radio]), select, textarea')) {
      const id = el.id;
      const lab = id ? document.querySelector('label[for="' + id + '"]') : null;
      const nm = el.getAttribute('aria-label') || el.getAttribute('placeholder') || el.getAttribute('title') || (lab && lab.innerText) || '';
      if (!nm.trim()) out.unlabeled.push({id, cls: (el.className||'').toString().slice(0,30), type: el.type});
    }
  });
  return JSON.stringify(out);
}"""

TXT = r"""() => {
  const vis = [...document.querySelectorAll('section[data-view]')].filter(s => !s.hidden)[0];
  if (!vis) return '[]';
  const out = [];
  const w = document.createTreeWalker(vis, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = (n.nodeValue || '').replace(/\s+/g, ' ');
    if (!t.trim()) continue;
    const el = n.parentElement; if (!el || el.closest('[hidden]') || el.closest('svg') || el.closest('script') || el.closest('style')) continue;
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    if (/  +/.test(n.nodeValue) || /\s+[,.)]/.test(t) || /\(\s+/.test(t))
      out.push({k: 'space', cls: (el.className||el.tagName).toString().slice(0,24), t: t.trim().slice(0,50)});
    if (/\b(등급|등)\b/.test(t) && /[0-9]\s*(등급|등)/.test(t)) {
      const m = t.match(/[0-9.−-]+\s*(등급|등)/g); if (m && m.some(x => x.includes('등') && !x.includes('등급'))) out.push({k:'unit', cls:(el.className||el.tagName).toString().slice(0,24), t:t.trim().slice(0,60)});
    }
  }
  return JSON.stringify(out.slice(0, 60));
}"""

report = {}
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    for w, h, mob in [(390, 844, True), (1280, 800, False)]:
        ctx, pg, errs = T.open_page(br, BASE, 'mobile.html' if mob else 'desktop.html', '#today', viewport=(w, h), mobile=mob)
        pg.evaluate("try{ document.getElementById('firstVisit').hidden = true; }catch(e){}")
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        pg.wait_for_timeout(1800)
        rp = {'hit': {}, 'ptr': {}, 'clip': {}, 'txt': {}}
        for st in STATES:
            errs.clear()
            pg.evaluate("(s) => { location.hash = '#' + s; window.scrollTo(0,0); }", st)
            pg.wait_for_timeout(650 if st not in ('live', 'skymap', 'sites', 'spacearchive', 'news') else 1200)
            hit = json.loads(pg.evaluate(HIT, None))
            hit = [x for x in hit if not (x['tag'] == 'INPUT' and x['w'] <= 18 and x['h'] <= 18 and 'checkbox' not in x['cls'] and x['hitH'] >= 24)]
            if hit: rp['hit'][st] = hit
            ptr = json.loads(pg.evaluate(PTR))
            if ptr: rp['ptr'][st] = ptr
            c = json.loads(pg.evaluate(CLIP))
            cc = {k: v for k, v in c.items() if v}
            if cc: rp['clip'][st] = cc
            t = json.loads(pg.evaluate(TXT))
            if t: rp['txt'][st] = t
        report['%dx%d' % (w, h)] = rp
        print('===== %dx%d =====' % (w, h))
        print('HIT:', json.dumps(rp['hit'], ensure_ascii=False)[:2500])
        print('PTR:', json.dumps(rp['ptr'], ensure_ascii=False)[:2500])
        print('CLIP:', json.dumps(rp['clip'], ensure_ascii=False)[:2500])
        print('TXT:', json.dumps(rp['txt'], ensure_ascii=False)[:2500])
        ctx.close()
    br.close()
pathlib.Path('/workspace/tmp/v3205/probe.json').write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')
print('WROTE /workspace/tmp/v3205/probe.json')

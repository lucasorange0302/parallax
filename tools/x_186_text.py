#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""텍스트 전수 수집 — 20화면(390·1280·레드)의 보이는 글자 + 잘린 글자."""
import json, sys, re
sys.path.insert(0, '/workspace/astronomy-site/tools')
import test_v38 as T
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'https://parallax-kr.vercel.app'
STATES = ['today', 'live', 'skymap', 'catalog', 'calendar', 'sites', 'plan', 'board', 'mysky',
          'learn', 'guide', 'glossary', 'science', 'records', 'news', 'spacearchive', 'notices',
          'lab', 'manual', 'mypage']

COLLECT = r"""() => {
  const sec = document.querySelector('section[data-view]:not([hidden])');
  if (!sec) return 'null';
  const rows = [];
  const walker = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT, null);
  let n;
  while ((n = walker.nextNode())) {
    const t = (n.nodeValue || '').replace(/\s+/g, ' ').trim();
    if (t.length < 1) continue;
    const el = n.parentElement;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;
    const s = getComputedStyle(el);
    if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity < .15) continue;
    const clip = el.scrollWidth - el.clientWidth;
    const ell = s.textOverflow === 'ellipsis' || (s.overflow !== 'visible' && clip > 1);
    rows.push({t: t.slice(0, 200), cls: (el.className || el.tagName).toString().slice(0, 44),
      tag: el.tagName, clip: clip > 1 ? clip : 0, ell, title: (el.getAttribute('title') || '').slice(0, 40),
      size: Math.round(parseFloat(s.fontSize) * 10) / 10, w: s.fontWeight});
  }
  return JSON.stringify(rows);
}"""

out = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for (w, mob) in [(390, True), (1280, False)]:
        page = 'mobile.html' if mob else 'desktop.html'
        ctx, pg, errs = T.open_page(br, BASE, page, '#today', viewport=(w, 844 if mob else 800), mobile=mob)
        pg.evaluate("try { document.getElementById('firstVisit').hidden = true; } catch (e) {}")
        # 탭·펼침 등 숨은 내용도 보이도록: 각 화면에서 details 모두 열기
        for st in STATES:
            pg.evaluate("s => { location.hash = '#' + s; }", st)
            pg.wait_for_timeout(400)
            pg.evaluate("() => { document.querySelectorAll('section[data-view]:not([hidden]) details').forEach(d => d.open = true); }")
            pg.wait_for_timeout(150)
            out['%d/%s' % (w, st)] = json.loads(pg.evaluate(COLLECT))
        ctx.close()
    br.close()

json.dump(out, open('/workspace/tmp/x186_text.json', 'w'), ensure_ascii=False, indent=1)

rows = []
for k, v in out.items():
    if not v: continue
    for r in v:
        r['screen'] = k
        rows.append(r)
print('글자 노드', len(rows))

# 1. 잘린 글자
clip = [r for r in rows if r['clip'] > 2]
print('\n[잘린 글자] %d' % len(clip))
seen = set()
for r in clip:
    key = (r['cls'], r['t'][:30])
    if key in seen: continue
    seen.add(key)
    print('  %-12s %-30s clip=%d title=%s | %.40s' % (r['screen'], r['cls'][:30], r['clip'], r['title'][:25], r['t']))

# 2. 단위·기호 표기
pats = {
  'km 앞 공백': r'\d\s+km\b', 'km 붙임': r'\dkm\b', 'm 앞 공백': r'\d\s+m\b', 'm 붙임': r'\d+m(?!\w)',
  '도 붙임': r'\d°', '도 공백': r'\d\s+°', '퍼센트 붙임': r'\d%', '퍼센트 공백': r'\d\s+%',
  '물결 범위': r'\d\s*~\s*\d', '줄표 범위': r'\d\s*[–—]\s*\d', '하이픈 범위': r'\d\s*-\s*\d',
  '곱셈 x': r'\d\s*[xX×]\s*\d', '등급': r'\d+(\.\d+)?\s*등급', '시': r'\d{2}:\d{2}',
  '시각 한글': r'\d{1,2}시\s*\d{0,2}분?', '개월': r'\d+월\s*\d+일',
}
for name, p in pats.items():
    hits = [r for r in rows if re.search(p, r['t'])]
    ex = []
    seen = set()
    for r in hits:
        for m in re.finditer(p, r['t']):
            s = r['t'][max(0, m.start()-12):m.end()+8]
            if s in seen: continue
            seen.add(s)
            ex.append('%s〔%s〕' % (s, r['screen']))
            break
    print('\n[%s] %d  %s' % (name, len(hits), ' / '.join(ex[:8])))

# 3. 같은 뜻 다른 표기
pairs = [('라이브 뷰', '라이브뷰'), ('레드 라이트', '레드라이트'), ('오늘밤', '오늘 밤'),
         ('D-Day', '디데이'), ('Bortle', '보틀'), ('전천', '전천('), ('플레이아데스', '플레이아데스성단')]
for a, b in pairs:
    na = sum(1 for r in rows if a in r['t']); nb = sum(1 for r in rows if b in r['t'])
    if na or nb: print('표기 %s=%d  %s=%d' % (a, na, b, nb))

# 4. 같은 글자가 두 번
dup = [r for r in rows if re.search(r'(\b\S+\b)\s+\1', r['t']) or re.search(r'(.)\1\1', r['t'])]
print('\n[같은 말 반복] %d' % len(dup))
for r in dup[:15]:
    print('  %-12s %-24s %s' % (r['screen'], r['cls'][:24], r['t'][:60]))

# 5. 문장부호 겹침
punc = [r for r in rows if re.search(r'[·,]\s*[·,]|[.．]\s*\.|\s{2,}', r['t']) or re.search(r'[가-힣]\s+[.,]', r['t'])]
print('\n[문장부호 이상] %d' % len(punc))
for r in punc[:12]:
    print('  %-12s %-24s %s' % (r['screen'], r['cls'][:24], r['t'][:70]))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PARALLAX 관측 명소 34곳 siteUrl 전수 점검 (2026-12-14 낮 점검판)

  · data.js D.sites 의 siteUrl 34개를 HTTP GET 으로 열어 상태·최종 주소·제목 확인
  · 200 이어도 meta refresh·오류 페이지·빈 문서(<200바이트)는 실패로 봅니다
  · 병렬 6개로 돌려 오래 걸리는 곳(응답 없음)이 전체를 붙잡지 않게 합니다
  · 방화벽 차단(WAF)과 실제 주소 변경을 구분해 분류만 합니다 — 수정은 사람이 판단
"""
import concurrent.futures as cf
import json
import pathlib
import re
import ssl
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0 Safari/537.36')
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE
WAF = ('firewall security policies', 'Web firewall', '방화벽', 'Detect client IP',
       'Access Denied', 'errorDeny')


def load_sites():
    src = (ROOT / 'data.js').read_text(encoding='utf-8')
    i = src.index('const sites = [')
    j = src.index('/* ------------------------------------------------------------------ 천체 도감 */')
    blk = src[i:j]
    items = []
    for m in re.finditer(r"name:\s*[\"']([^\"']+)[\"']", blk):
        seg_end = blk.find('tags:', m.end())
        seg = blk[m.end():seg_end if seg_end > 0 else m.end() + 1200]
        u = re.search(r"siteUrl:\s*'([^']+)'", seg)
        items.append({'name': m.group(1), 'url': u.group(1) if u else None})
    return items


def probe(it):
    url = it['url']
    if not url:
        return dict(it, status=0, err='no url', verdict='URL 없음')
    req = urllib.request.Request(url, headers={
        'User-Agent': UA, 'Accept-Language': 'ko-KR,ko;q=0.9',
        'Accept': 'text/html,application/xhtml+xml,*/*;q=0.8'})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
            body = r.read(6000)
            status, final, err = r.status, r.geturl(), ''
    except urllib.error.HTTPError as e:
        try:
            body = e.read(6000)
        except Exception:                                          # noqa: BLE001
            body = b''
        status, final, err = e.code, url, 'HTTPError'
    except Exception as e:                                        # noqa: BLE001
        body = b''
        status, final, err = 0, url, type(e).__name__
    sec = round(time.time() - t0, 1)
    txt = body.decode('utf-8', 'replace')
    t = re.search(r'<title[^>]*>(.*?)</title>', txt, re.S | re.I)
    title = re.sub(r'\s+', ' ', t.group(1)).strip()[:44] if t else ''
    refresh = re.search(r'http-equiv=["\']?refresh', txt, re.I)
    waf = next((w for w in WAF if w.lower() in txt.lower()), '')
    if err:
        verdict = '확인 불가 (%s %s)' % (err, sec)
    elif status == 200 and not refresh and len(body) >= 200 and not waf:
        verdict = '정상'
    elif waf or (refresh and 'error' in txt.lower()):
        verdict = '방화벽 차단'
    elif refresh:
        verdict = 'meta refresh'
    else:
        verdict = '이상 (%s)' % status
    return dict(it, status=status, final=final, sec=sec, bytes=len(body),
                title=title, err=err, waf=waf, verdict=verdict)


def main():
    items = [i for i in load_sites()]
    print('명소 %d곳' % len(items), flush=True)
    out = []
    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        for r in ex.map(probe, items):
            out.append(r)
            print('%-3s %-6s %-26s %s' % (r['status'], r['sec'], r['name'][:26],
                                          (r['title'] or r['verdict'])[:60]), flush=True)
    tally = {}
    for r in out:
        tally[r['verdict']] = tally.get(r['verdict'], 0) + 1
    print('\n분류:', json.dumps(tally, ensure_ascii=False))
    for r in out:
        if r['verdict'] != '정상':
            print('  ! %-24s %-16s %s' % (r['name'], r['verdict'], r['url']))
    (ROOT.parent / 'tmplogs' / 'sites_2026-12-14.json').parent.mkdir(exist_ok=True)
    (ROOT.parent / 'tmplogs' / 'sites_2026-12-14.json').write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()

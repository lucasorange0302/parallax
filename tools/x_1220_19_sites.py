#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.213 — 관측 명소 34곳 URL HTTP 실측 + Supabase pending_moderation_count + 공개 글/사진 수."""
import json, re, pathlib, urllib.request, urllib.error, ssl, collections
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).resolve().parent.parent
s = (ROOT / 'data.js').read_text(encoding='utf-8')
block = s[s.index('  const sites = ['):s.index('  const ', s.index('  const sites = [') + 10)]
sites = re.findall(r"name:\s*[\"']([^\"']+)[\"'][^{}]*?siteUrl:\s*'([^']+)'", block, flags=re.S)
print('sites found', len(sites))
ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'

def chk(it):
    name, url = it
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,*/*'})
            with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
                r.read(1000)
                return [name, url, str(r.status)]
        except urllib.error.HTTPError as e:
            last = str(e.code)
        except Exception as e:
            last = 'ERR ' + type(e).__name__ + ':' + str(e)[:50]
    return [name, url, last]

with ThreadPoolExecutor(max_workers=8) as ex:
    res = list(ex.map(chk, sites))
cnt = collections.Counter(r[2] if r[2] in ('200',) else ('404' if r[2] == '404' else r[2]) for r in res)
for name, url, st in res:
    print(('OK ' if st == '200' else 'BAD'), name, st, url[:100])
print('SUMMARY', dict(cnt))
pathlib.Path('/workspace/tools-out/sites_1220_19.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')

key = re.search(r"key: '([^']+)'", (ROOT / 'auth.js').read_text(encoding='utf-8')).group(1)

def rpc(name, body=b'{}'):
    req = urllib.request.Request('https://plwiefzmfqsfsriohzpd.supabase.co/rest/v1/rpc/' + name, data=body, method='POST',
                                 headers={'apikey': key, 'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.status, r.read().decode()

def get(q):
    req = urllib.request.Request('https://plwiefzmfqsfsriohzpd.supabase.co/rest/v1/' + q,
                                 headers={'apikey': key, 'Authorization': 'Bearer ' + key, 'Prefer': 'count=exact'})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.status, r.read().decode()[:300], r.headers.get('content-range')

try: print('pending_moderation_count', rpc('pending_moderation_count'))
except Exception as e: print('pending ERR', e)
for q in ('board_posts?status=eq.approved&select=id,title', 'sky_photos?status=eq.approved&select=id,title', 'board_comments?status=eq.approved&select=id'):
    try: print(q, get(q))
    except Exception as e: print(q, 'ERR', e)

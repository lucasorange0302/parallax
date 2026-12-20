#!/usr/bin/env python3
import json, re, pathlib, urllib.request, urllib.error, ssl
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).resolve().parent.parent
s = (ROOT/'data.js').read_text(encoding='utf-8')
block = s[s.index('  const sites = ['):s.index('  const ', s.index('  const sites = [')+10)]
sites = re.findall(r"name:\s*[\"']([^\"']+)[\"'][^{}]*?siteUrl:\s*'([^']+)'", block, flags=re.S)
print('sites found', len(sites))
ctx = ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
def chk(it):
    name, url = it
    try:
        req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept':'text/html,*/*'})
        with urllib.request.urlopen(req, timeout=15, context=ctx) as r:
            body = r.read(6000).decode('utf-8','ignore')
            return (name, url, r.status, body[:200].replace('\n',' '))
    except urllib.error.HTTPError as e:
        return (name, url, e.code, '')
    except Exception as e:
        return (name, url, 0, type(e).__name__ + ':' + str(e)[:60])
with ThreadPoolExecutor(max_workers=8) as ex:
    res = list(ex.map(chk, sites))
import collections
cnt = collections.Counter()
for name, url, st, note in res:
    tag = 'OK' if st == 200 else ('NOCONTACT' if st == 0 else str(st))
    cnt[tag] += 1
    print(tag, name, url, '|', note[:90] if tag!='OK' else '')
print('SUMMARY', dict(cnt))
# Supabase
key = re.search(r"key: '([^']+)'", (ROOT/'auth.js').read_text(encoding='utf-8')).group(1)
def rpc(name):
    req = urllib.request.Request('https://plwiefzmfqsfsriohzpd.supabase.co/rest/v1/rpc/'+name,
        data=b'{}', method='POST', headers={'apikey': key, 'Authorization': 'Bearer '+key, 'Content-Type':'application/json'})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.status, r.read().decode()
for n in ('pending_moderation_count',):
    try: print(n, rpc(n))
    except Exception as e: print(n, 'ERR', e)

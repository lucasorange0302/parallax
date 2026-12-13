import json, re, subprocess, sys, pathlib, urllib.request, ssl
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT/'data.js').read_text(encoding='utf-8')
def sub_sites(src):
    i = src.index('const sites = [')
    depth = 0
    for k in range(i + len('const sites = '), len(src)):
        if src[k] == '[': depth += 1
        elif src[k] == ']':
            depth -= 1
            if depth == 0:
                return src[i + len('const sites = ') + 1:k]
    return ''
src = sub_sites(src)
# D.sites 배열에서 url: '...' 만 뽑습니다
body = src
items = re.findall(r"""name:\s*(['"])(.*?)\1[^}]*?siteUrl:\s*(['"])([^'"]+)\3""", body, re.S)
items = [(b, d) for _a, b, _c, d in items]
print('sites', len(items))
ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
BAD = {}
ok_n = 0
for name, url in items:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'})
        with urllib.request.urlopen(req, timeout=18, context=ctx) as r:
            code = r.status; data = r.read(4000)
        title = re.search(rb'<title[^>]*>(.*?)</title>', data, re.S)
        t = title.group(1).decode('utf-8', 'replace').strip()[:40] if title else ''
        print('%-3d %-34s %s' % (code, name[:34], t))
        if code == 200: ok_n += 1
        else: BAD[name] = code
    except Exception as e:
        print('ERR %-34s %s' % (name[:34], str(e)[:80]))
        BAD[name] = str(e)[:80]
print('\n200:', ok_n, '/', len(items))
print('문제:', json.dumps(BAD, ensure_ascii=False, indent=1))

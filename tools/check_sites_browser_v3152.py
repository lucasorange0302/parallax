import sys, pathlib, re, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright
TARGETS = {
 '영양 반딧불이천문대': 'https://www.yytour.go.kr/tour/attraction/view?idx=108',
 '영천 보현산천문과학관': 'https://www.yc.go.kr/tour/board/view.yc?idx=1036',
 '김해천문대': 'https://www.gimhae.go.kr/space/',
 '부산시민천문대 (금련산)': 'https://www.busan.go.kr/astronomy',
}
# 실제 data.js 의 주소로 바꿉니다
import re as _re
src = pathlib.Path('data.js').read_text(encoding='utf-8')
i = src.index('const sites = ['); depth=0
for k in range(i+len('const sites = '), len(src)):
    if src[k]=='[': depth+=1
    elif src[k]==']':
        depth-=1
        if depth==0: body=src[i+len('const sites = ')+1:k]; break
for _a,name,_c,url in _re.findall(r"""name:\s*(['"])(.*?)\1[^}]*?siteUrl:\s*(['"])([^'"]+)\3""", body, _re.S):
    if name in TARGETS: TARGETS[name] = url
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(locale='ko-KR', timezone_id='Asia/Seoul')
    for name, url in TARGETS.items():
        pg = ctx.new_page()
        try:
            r = pg.goto(url, wait_until='domcontentloaded', timeout=25000)
            pg.wait_for_timeout(1500)
            title = (pg.title() or '')[:50]
            txt = pg.evaluate("() => (document.body ? document.body.innerText : '').replace(/\\s+/g,' ').slice(0,120)")
            print('%-5s %-26s %s | %s | %s' % (r.status if r else '-', name, title, url[:60], txt[:70]))
        except Exception as e:
            print('ERR   %-26s %s | %s' % (name, url[:60], str(e)[:70]))
        pg.close()
    ctx.close(); br.close()

import asyncio, sys
from playwright.async_api import async_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8811/mobile.html'

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, service_workers='block')
        await ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1')}catch(e){}")
        pg = await ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append('PAGEERROR: ' + str(e)))
        pg.on('console', lambda m: errs.append('CONSOLE ' + m.type + ': ' + m.text) if m.type == 'error' else None)
        await pg.goto(URL, wait_until='networkidle')
        await pg.wait_for_timeout(1500)
        try:
            await pg.evaluate("document.querySelectorAll('#bwWelcome,[data-bww-close]').forEach(e=>e.remove())")
        except Exception: pass
        print('welcome', await pg.evaluate("!!document.querySelector('#bwWelcome')"))
        print('title', await pg.title())
        print('version', await pg.evaluate("document.querySelector('#appVer') && document.querySelector('#appVer').textContent"))
        print('conalias', await pg.evaluate("!!window.CON_ALIAS && Object.keys(CON_ALIAS).length"))
        print('star', await pg.evaluate("!!window.StarIndex"))
        # open catalog
        await pg.evaluate("location.hash='#catalog'")
        await pg.wait_for_timeout(800)
        print('catTabs', await pg.evaluate("document.querySelectorAll('.cat-tab').length"))
        # search 천칭
        await pg.fill('#searchInput', '천칭')
        await pg.wait_for_timeout(1200)
        print('conhits', await pg.evaluate("document.querySelectorAll('[data-con-hit]').length"))
        print('count', await pg.evaluate("document.querySelector('#catalogCount').textContent"))
        # search 백조
        await pg.fill('#searchInput', '백조')
        await pg.wait_for_timeout(1200)
        print('백조 cards', await pg.evaluate("document.querySelectorAll('#catalogGrid .obj-card').length"))
        print('백조 first', await pg.evaluate("document.querySelector('#catalogGrid .obj-name') && document.querySelector('#catalogGrid .obj-name').textContent"))
        # star index
        await pg.evaluate("StarIndex.load()")
        await pg.wait_for_timeout(2500)
        print('starReady', await pg.evaluate("StarIndex.ready"), await pg.evaluate("StarIndex.indexed()"))
        await pg.fill('#searchInput', 'HIP 91262')
        await pg.wait_for_timeout(1200)
        print('HIP cards', await pg.evaluate("document.querySelectorAll('#catalogGrid .obj-card').length"))
        print('HIP names', await pg.evaluate("[...document.querySelectorAll('#catalogGrid .obj-name')].map(x=>x.textContent).slice(0,5)"))
        await pg.fill('#searchInput', '베가')
        await pg.wait_for_timeout(1000)
        print('베가 names', await pg.evaluate("[...document.querySelectorAll('#catalogGrid .obj-name')].map(x=>x.textContent).slice(0,6)"))
        await pg.fill('#searchInput', '')
        await pg.wait_for_timeout(500)
        # live art
        await pg.evaluate("location.hash='#live'")
        await pg.wait_for_timeout(1200)
        print('artchip', await pg.evaluate("!!document.querySelector('#liveArtChip')"))
        await pg.click('#liveArtChip')
        await pg.wait_for_timeout(2500)
        print('artOn', await pg.evaluate("ConArt.on"), 'artDrawn', await pg.evaluate("window.OneulBam && OneulBam.live && OneulBam.live.artDrawn"))
        await pg.screenshot(path='/workspace/tmp/check-live.png')
        print('errors', errs[:10])
        await b.close()

asyncio.run(main())

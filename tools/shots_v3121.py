import asyncio, pathlib
from playwright.async_api import async_playwright

OUT = pathlib.Path('/workspace/screenshots/v3121')
OUT.mkdir(parents=True, exist_ok=True)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for w, h, tag in ((390, 844, 'ph390'), (1280, 900, 'desk1280')):
            ctx = await b.new_context(viewport={'width': w, 'height': h}, is_mobile=(w < 500), has_touch=(w < 500),
                                      service_workers='block', device_scale_factor=2 if w < 500 else 1)
            await ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1');localStorage.setItem('bw.live.conArt','1')}catch(e){}")
            pg = await ctx.new_page()
            await pg.goto('http://127.0.0.1:8811/mobile.html' if w < 500 else 'http://127.0.0.1:8811/desktop.html',
                          wait_until='networkidle')
            await pg.wait_for_timeout(1500)
            # live art ON
            await pg.evaluate("location.hash='#live'")
            await pg.wait_for_timeout(1600)
            await pg.screenshot(path=str(OUT / (tag + '-live-art-on.png')))
            # catalog search 천칭 (top of grid)
            await pg.evaluate("location.hash='#catalog'")
            await pg.wait_for_timeout(700)
            await pg.fill('#searchInput', '천칭')
            await pg.wait_for_timeout(1500)
            await pg.evaluate("document.querySelector('#catalogGrid').scrollIntoView({block:'start'})")
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(OUT / (tag + '-catalog-search-chuncheong.png')))
            # C2 with tones: search 거문고자리 then close? show c2 grid
            await pg.fill('#searchInput', '')
            await pg.wait_for_timeout(600)
            await pg.evaluate("document.querySelector('#c2q') && document.querySelector('#c2q').scrollIntoView({block:'start'})")
            await pg.wait_for_timeout(2500)
            await pg.screenshot(path=str(OUT / (tag + '-catalog-c2-tones.png')))
            # star detail with absolute magnitude & aliases
            await pg.fill('#searchInput', 'HIP 91262')
            await pg.wait_for_timeout(1600)
            await pg.evaluate("document.querySelector('#catalogGrid .obj-card').click()")
            await pg.wait_for_timeout(2600)
            await pg.screenshot(path=str(OUT / (tag + '-detail-vega.png')))
            await pg.evaluate("document.querySelector('#spaceModal .sm-close').click()")
            # learn qna / history / lab
            await pg.evaluate("location.hash='#learn'")
            await pg.wait_for_timeout(700)
            await pg.evaluate("document.querySelector('[data-learn-tab=\"qna\"]')?.click()")
            await pg.wait_for_timeout(900)
            await pg.evaluate("document.querySelector('#learnQnaBody').scrollIntoView({block:'start'})")
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(OUT / (tag + '-learn-qna.png')))
            await pg.evaluate("document.querySelector('[data-learn-tab=\"history\"]')?.click()")
            await pg.wait_for_timeout(500)
            await pg.evaluate("document.querySelector('[data-hview=\"who\"]')?.click()")
            await pg.wait_for_timeout(500)
            await pg.evaluate("document.querySelector('#historyTimeline').scrollIntoView({block:'start'})")
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(OUT / (tag + '-learn-history-who.png')))
            await pg.evaluate("document.querySelector('[data-learn-tab=\"lab\"]')?.click()")
            await pg.wait_for_timeout(1200)
            await pg.evaluate("document.querySelector('#learnLabBody').scrollIntoView({block:'start'})")
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(OUT / (tag + '-lab.png')))
            await ctx.close()
        await b.close()

asyncio.run(main())

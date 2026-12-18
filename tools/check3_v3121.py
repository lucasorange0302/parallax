import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, service_workers='block', device_scale_factor=2)
        await ctx.add_init_script("try{localStorage.setItem('bw.welcome.seen','1')}catch(e){}")
        pg = await ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://127.0.0.1:8811/mobile.html', wait_until='networkidle')
        await pg.wait_for_timeout(800)
        await pg.evaluate("location.hash='#catalog'")
        await pg.wait_for_timeout(500)
        await pg.fill('#searchInput', '별 Vega')
        await pg.wait_for_timeout(1500)
        print('별Vega top', await pg.evaluate("[...document.querySelectorAll('#catalogGrid .obj-name')].map(x=>x.textContent).slice(0,4)"))
        await pg.fill('#searchInput', '베가')
        await pg.wait_for_timeout(900)
        print('베가 top', await pg.evaluate("[...document.querySelectorAll('#catalogGrid .obj-name')].map(x=>x.textContent).slice(0,5)"))
        await pg.fill('#searchInput', 'NGC 891')
        await pg.wait_for_timeout(900)
        await pg.evaluate("document.querySelector('#catalogGrid [data-wide-obj]') && document.querySelector('#catalogGrid .obj-card').click()")
        await pg.wait_for_timeout(2500)
        print('photo src', await pg.evaluate("document.querySelector('#smPhoto img') && document.querySelector('#smPhoto img').src.slice(0,200)"))
        print('photo state', await pg.evaluate("document.querySelector('#smPhoto .catphoto') && document.querySelector('#smPhoto .catphoto').getAttribute('data-state')"))
        print('credit', await pg.evaluate("document.querySelector('#smPhoto .cp-credit') && document.querySelector('#smPhoto .cp-credit').textContent.slice(0,100)"))
        await pg.screenshot(path='/workspace/tmp/detail-ngc891.png')
        await pg.evaluate("document.querySelector('#spaceModal .sm-close').click()")
        print('c2total', await pg.evaluate("document.querySelector('#c2total') && document.querySelector('#c2total').textContent"))
        # default C2 list count after load
        await pg.evaluate("document.querySelector('#c2q').focus()")
        await pg.wait_for_timeout(2500)
        print('c2total2', await pg.evaluate("document.querySelector('#c2total') && document.querySelector('#c2total').textContent"))
        print('errors', errs[:5])
        await b.close()
asyncio.run(main())

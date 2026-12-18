import asyncio
from playwright.async_api import async_playwright

CASES = ['술라파트', '거문고자리 베타', '주베네스하말리', 'HIP 91262', 'HIP 95497', '거문고자리']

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
        for q in CASES:
            await pg.fill('#searchInput', q)
            await pg.wait_for_timeout(1100)
            names = await pg.evaluate("[...document.querySelectorAll('#catalogGrid .obj-name')].map(x=>x.textContent).slice(0,6)")
            cnt = await pg.evaluate("document.querySelector('#catalogCount').textContent")
            print(q, '→', names, '|', cnt[:90])
        # open a star index card
        await pg.fill('#searchInput', 'HIP 95497')
        await pg.wait_for_timeout(1100)
        cards = await pg.evaluate("[...document.querySelectorAll('#catalogGrid .obj-card')].map(x=>x.outerHTML.slice(0,120))")
        print('cards', cards[:1])
        await pg.evaluate("document.querySelector('#catalogGrid .obj-card [data-wide-obj]')?.click() || document.querySelector('#catalogGrid .obj-card').click()")
        await pg.wait_for_timeout(1200)
        print('modal title', await pg.evaluate("document.querySelector('#smTitle')?.textContent"))
        print('facts', await pg.evaluate("[...document.querySelectorAll('#smFacts > div')].map(x=>x.innerText.replace(/\\n/g,' '))"))
        print('desc', await pg.evaluate("document.querySelector('#smDesc')?.textContent.slice(0,120)"))
        print('errors', errs[:5])
        await b.close()
asyncio.run(main())

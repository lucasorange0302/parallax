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
        await pg.wait_for_timeout(900)
        await pg.evaluate("location.hash='#catalog'")
        await pg.wait_for_timeout(500)
        await pg.fill('#searchInput', '작은개')
        await pg.wait_for_timeout(1000)
        print('members before:', await pg.evaluate("!!document.querySelector('[data-con-hit]')"))
        await pg.evaluate("document.querySelector('[data-con-hit]').click()")
        await pg.wait_for_timeout(900)
        print('title', await pg.evaluate("document.querySelector('#modalTitle').textContent"))
        print('alias', await pg.evaluate("document.querySelector('.md-alias') && document.querySelector('.md-alias').textContent"))
        print('members', await pg.evaluate("[...document.querySelectorAll('.con-member-list li')].map(x=>x.textContent.replace(/\\s+/g,' ').slice(0,50))"))
        await pg.screenshot(path='/workspace/tmp/con-cmi.png')
        await pg.evaluate("document.querySelector('#modalClose').click()")
        # 백조 search shows con card
        await pg.fill('#searchInput', '백조')
        await pg.wait_for_timeout(900)
        print('백조 con card', await pg.evaluate("document.querySelector('[data-con-hit]') && document.querySelector('[data-con-hit] .obj-name').textContent"))
        # search RR 리라
        await pg.fill('#searchInput', 'RR 리라')
        await pg.wait_for_timeout(1500)
        print('RR', await pg.evaluate("[...document.querySelectorAll('#catalogGrid .obj-name')].map(x=>x.textContent).slice(0,5)"))
        # score: 작은개자리 members should start with 프로키온/고메이사
        print('errors', errs[:5])
        await b.close()
asyncio.run(main())

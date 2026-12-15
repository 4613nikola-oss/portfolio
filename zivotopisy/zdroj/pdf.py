import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page()
        for k in ['kanc','eshop','banka','tester']:
            await pg.goto(f'file:///home/claude/cvgen/cv_{k}.html'); await pg.wait_for_timeout(500)
            await pg.pdf(path=f'Zivotopis_Nikola_Paluskova_{k}.pdf',format='A4',print_background=True,prefer_css_page_size=True)
        await b.close()
asyncio.run(main())

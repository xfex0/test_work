#Playwright

import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        await page.goto("https://brain.com.ua/")
        await page.fill('//input[@name="search"]', "Apple iPhone 15 128GB Black")
        await page.press('//input[@name="search"]', "Enter")

        await page.wait_for_selector('//div[@class="product-card__title"]/a')
        await page.click('//div[@class="product-card__title"]/a')

        title = await page.text_content('//h1[@class="product__title"]')
        price = await page.text_content('//span[@class="product-price__cost"]')
        code = await page.text_content('//span[@class="product__code"]')

        print({
            "title": title,
            "price": price,
            "code": code
        })

        await browser.close()

asyncio.run(run())

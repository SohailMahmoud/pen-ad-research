#!/usr/bin/env python3
"""Debug script to understand the Afis page structure"""

import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context(
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        )
        page = await context.new_page()

        try:
            print("Navigating to Afis page...")
            await page.goto('https://www.matbafix.com/afis-baski-fiyatlari', wait_until='networkidle')
            print("Page loaded")

            # Wait for user to inspect
            print("\n" + "=" * 80)
            print("Browser is open. Please inspect the page and fill out the form manually.")
            print("Press Enter in this terminal once you have filled in the form and see pricing...")
            print("=" * 80)
            input()

            # Get page structure
            html = await page.evaluate('() => document.body.innerHTML')
            print(f"\nTotal HTML length: {len(html)}")

            # Find all forms
            forms = await page.query_selector_all('form')
            print(f"\nForms found: {len(forms)}")

            # Find all select elements
            selects = await page.query_selector_all('select')
            print(f"Select elements: {len(selects)}")
            for sel in selects[:10]:
                name = await sel.get_attribute('name')
                print(f"  - {name}")

            # Find elements with 'tutar' in their id
            tutar_elements = await page.query_selector_all('[id*="tutar"], [id*="tutar"]')
            print(f"\nElements with 'tutar' in ID: {len(tutar_elements)}")
            for el in tutar_elements:
                id_attr = await el.get_attribute('id')
                text = await el.inner_text()
                print(f"  - {id_attr}: {text[:50]}")

            # Get all elements with text content that looks like pricing
            pricing_text = await page.evaluate('''
            () => {
                const results = [];
                document.querySelectorAll('*').forEach(el => {
                    const text = el.textContent || el.innerText || '';
                    if (/\\d+[.,]\\d{2}/.test(text) && text.length < 50) {
                        results.push({
                            tag: el.tagName,
                            id: el.id,
                            className: el.className,
                            text: text.trim()
                        });
                    }
                });
                return results.slice(0, 50);
            }
            ''')

            print(f"\nElements with pricing-like text:")
            for item in pricing_text:
                print(f"  {item['tag']} (id={item['id']}, class={item['className']}): {item['text']}")

            print("\n" + "=" * 80)
            print("Press Enter to close browser...")
            input()

        finally:
            await browser.close()

if __name__ == '__main__':
    asyncio.run(main())

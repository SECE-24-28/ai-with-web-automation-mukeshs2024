import asyncio
from playwright.async_api import async_playwright, expect


async def test_website(url: str):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        print(f"Navigating to {url}")
        await page.goto(url)

        # Test 1: Page title is not empty
        title = await page.title()
        assert title, "Page title should not be empty"
        print(f"✅ Page title: {title}")

        # Test 2: Page loads successfully (no error status)
        response = await page.goto(url)
        assert response.status < 400, f"Page returned error status: {response.status}"
        print(f"✅ Page loaded with status: {response.status}")

        # Test 3: Check page has visible content
        await expect(page.locator("body")).to_be_visible()
        print("✅ Page body is visible")

              

        # Inside test_website(), add after body check:
        await page.fill("#user-name", "standard_user")
        await page.fill("#password", "secret_sauce")
        await page.click("#login-button")
        await expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
        print("✅ Login successful!")

        await browser.close()
        print("✅ All tests passed!")


if __name__ == "__main__":
    TARGET_URL = "https://www.saucedemo.com"  # Replace with your website URL
    asyncio.run(test_website(TARGET_URL))

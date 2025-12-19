from asyncio import run
from os import startfile

from playwright.async_api import (
    Browser,
    BrowserContext,
    BrowserType,
    Page,
    async_playwright,
)

from .config import SEDAPAL_SUPPLY_NUMBER
from .sedapal import search_sedapal_supply


async def main() -> None:
    async with async_playwright() as playwright:
        browser_type: BrowserType = playwright.chromium
        browser: Browser = await browser_type.launch(channel="msedge", headless=False)
        browser_context: BrowserContext = await browser.new_context()
        page: Page = await browser_context.new_page()

        await search_sedapal_supply(page, SEDAPAL_SUPPLY_NUMBER)

        startfile("paper miku.pdf", "print")

    return None


if __name__ == "__main__":
    run(main())

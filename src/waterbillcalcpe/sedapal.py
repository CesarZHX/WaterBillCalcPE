from playwright.async_api import Locator, Page
from playwright_recaptcha.recaptchav2.async_solver import AsyncSolver

from .constants import SEDAPAL_SUPPLY_QUERY_URL


async def search_sedapal_supply(page: Page, suply_number: int) -> None:
    if not isinstance(page, Page):
        raise TypeError("page must be a playwright.async_api.Page instance")
    if not isinstance(suply_number, int):
        raise TypeError("suply_number must be an integer")
    if len(str(suply_number)) != 7:
        raise ValueError("suply_number must be a 7-digit integer")

    suply_input: Locator = page.locator('input[type="number"]')
    submit_button: Locator = page.locator('button[type="submit"]')

    await page.goto(SEDAPAL_SUPPLY_QUERY_URL)

    await suply_input.fill(str(suply_number))

    async with AsyncSolver(page) as solver:
        await solver.solve_recaptcha(wait=True)

    await submit_button.click()

    await page.pause()

    return None

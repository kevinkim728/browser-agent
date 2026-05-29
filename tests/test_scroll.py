import asyncio
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stagehand import AsyncStagehand
from dotenv import load_dotenv
from playwright.async_api import async_playwright

SCREENSHOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scroll_screenshots")

load_dotenv()

SCROLL_TESTS = [
    "scroll to the book titled 'Set Me Free'",
    "scroll down a lot",
]


async def test():
    client = AsyncStagehand(
        server="local",
        model_api_key=os.environ.get("OPENAI_API_KEY"),
        local_headless=False,
    )
    session = await client.sessions.start(
        model_name="openai/gpt-5.4-mini",
        browser={"type": "local", "launchOptions": {}},
        verbose=0,
    )

    playwright = await async_playwright().start()
    browser = await playwright.chromium.connect_over_cdp(session.data.cdp_url)
    context = browser.contexts[0] if browser.contexts else await browser.new_context()
    page = context.pages[0] if context.pages else await context.new_page()

    os.makedirs(SCREENSHOT_DIR, exist_ok=True)

    await session.navigate(url="https://books.toscrape.com")
    await page.wait_for_load_state("networkidle")

    scroll_height = await page.evaluate("document.body.scrollHeight")
    inner_height = await page.evaluate("window.innerHeight")
    print(f"scrollHeight: {scroll_height}, innerHeight: {inner_height}")

    for instruction in SCROLL_TESTS:
        print(f"\n{'='*60}")
        print(f"instruction: {instruction}")
        print('='*60)

        scroll_before = await page.evaluate("window.scrollY")
        result = await session.act(input=instruction, timeout=10000)
        await page.wait_for_load_state("networkidle")
        await asyncio.sleep(1)
        scroll_after = await page.evaluate("window.scrollY")

        print(f"success: {result.data.result.success}")
        print(f"message: {result.data.result.message}")
        print(f"action_description: {result.data.result.action_description}")
        print(f"scrollY: {scroll_before} -> {scroll_after}")

        filename = instruction.replace(" ", "_").replace("'", "") + ".png"
        await page.screenshot(path=os.path.join(SCREENSHOT_DIR, filename))
        print(f"screenshot saved: {filename}")

    await browser.close()
    await playwright.stop()
    await session.end()
    await client.close()


asyncio.run(test())

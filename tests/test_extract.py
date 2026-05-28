import asyncio
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stagehand import AsyncStagehand
from dotenv import load_dotenv
from playwright.async_api import async_playwright
from classes import ExtractedData

load_dotenv()

TESTS = [
    ("https://quotes.toscrape.com/scroll", "extract all visible quotes, their authors, and tags"),
    ("https://books.toscrape.com", "extract all book listings with their titles, prices, and ratings"),
    ("https://www.airbnb.com", "extract all visible property listings with their titles, prices, and locations"),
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

    for url, instruction in TESTS:
        print(f"\n{'='*60}")
        print(f"URL: {url}")
        print(f"Instruction: {instruction}")
        print('='*60)

        await session.navigate(url=url)
        await page.wait_for_load_state("networkidle")

        try:
            result = await session.extract(
                instruction=instruction,
                schema=ExtractedData,
                options={"timeout": 15000},
            )
            print(f"success: {result.success}")
            print(f"items returned: {len(result.data.result.items)}")
            for item in result.data.result.items[:3]:
                print(f"  - {item}")
        except Exception as e:
            print(f"exception: {e}")

    await browser.close()
    await playwright.stop()
    await session.end()
    await client.close()


asyncio.run(test())

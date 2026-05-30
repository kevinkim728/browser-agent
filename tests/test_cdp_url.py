import asyncio
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stagehand import AsyncStagehand
from dotenv import load_dotenv
from playwright.async_api import async_playwright
from classes import ExtractedData

load_dotenv()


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

    if session.data.cdp_url:
        async with async_playwright() as p:
            browser = await p.chromium.connect_over_cdp(session.data.cdp_url)
            context = browser.contexts[0] if browser.contexts else await browser.new_context()
            page = context.pages[0] if context.pages else await context.new_page()

            await session.navigate(url="https://airbnb.com")

            print("\n--- extract results ---")
            result = await session.extract(
                instruction="extract all property listings on the page",
                schema=ExtractedData,
                options={"timeout": 10000},
            )
            for item in result.data.result.items:
                print(item)

            await browser.close()

    await session.end()
    await client.close()


asyncio.run(test())

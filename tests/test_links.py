import asyncio
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stagehand import AsyncStagehand
from dotenv import load_dotenv
from playwright.async_api import async_playwright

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

    playwright = await async_playwright().start()
    browser = await playwright.chromium.connect_over_cdp(session.data.cdp_url)
    context = browser.contexts[0] if browser.contexts else await browser.new_context()
    page = context.pages[0] if context.pages else await context.new_page()

    await session.navigate(url="https://offerup.com/search?q=Fender+Stratocaster")
    await page.wait_for_load_state("load")
    await asyncio.sleep(1)

    links = await page.evaluate("() => Array.from(document.querySelectorAll('a[href]')).map(a => a.href)")

    print(f"\nTotal links found: {len(links)}")
    print("\nAll hrefs:")
    for link in links:
        print(f"  {link}")

    await browser.close()
    await playwright.stop()
    await session.end()
    await client.close()


asyncio.run(test())

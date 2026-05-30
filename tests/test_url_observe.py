import asyncio
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stagehand import AsyncStagehand
from dotenv import load_dotenv
from playwright.async_api import async_playwright

load_dotenv()


TESTS = [
    ("https://offerup.com/search?q=Fender+Stratocaster", "find all listing links on the page"),
    ("https://www.yelp.com/search?find_desc=sushi+restaurants&find_loc=Los+Angeles%2C+CA", "find all restaurant links on the page"),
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
        await page.wait_for_load_state("load")
        await asyncio.sleep(1.5)

        try:
            result = await session.observe(instruction=instruction)
            print(f"elements returned: {len(result.data.result)}")
            for item in result.data.result[:10]:
                print(f"  description: {item.description}")
                print(f"  selector:    {item.selector}")
                print(f"  method:      {item.method}")
                print(f"  arguments:   {item.arguments}")
                print()
        except Exception as e:
            print(f"exception: {e}")

    await browser.close()
    await playwright.stop()
    await session.end()
    await client.close()


asyncio.run(test())

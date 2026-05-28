import os
from stagehand import AsyncStagehand
from dotenv import load_dotenv

load_dotenv()

class BrowserSession:
    def __init__(self):
        self.client = None
        self.session = None

    async def get_page(self):
        if self.client is None:
            self.client = AsyncStagehand( # instatiates the class
                server="local",
                model_api_key=os.environ.get("OPENAI_API_KEY"),
                local_headless=False,
            )
            self.session = await self.client.sessions.start( # starts the browser
                model_name="openai/gpt-5.4-mini",
                browser={"type": "local", "launchOptions": {}},
                verbose=0
            )
        return self.session

    async def close(self):
        if self.session:
            await self.session.end()
            self.session = None
        if self.client:
            await self.client.close()
            self.client = None


browser_session = BrowserSession()


async def navigate_to(url: str) -> str:
    page = await browser_session.get_page()
    await page.navigate(url=url)
    return f"Navigated to {url}"


async def click_element(instruction: str) -> str:
    page = await browser_session.get_page()
    result = await page.act(input=instruction, timeout=10000)
    return result.data.result.message


async def type_text(instruction: str) -> str:
    page = await browser_session.get_page()
    result = await page.act(input=instruction, timeout=10000)
    return result.data.result.message


if __name__ == "__main__":
    import asyncio

    async def test():
        await navigate_to("https://google.com")
        await click_element("click the search bar")
        result = await type_text("type 'browser automation' into the search bar")
        print(result)
        await asyncio.sleep(5)
        await browser_session.close()

    asyncio.run(test())

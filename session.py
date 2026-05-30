import os
import asyncio
from stagehand import AsyncStagehand
from dotenv import load_dotenv
from playwright.async_api import async_playwright

load_dotenv()


class BrowserSession:
    def __init__(self):
        self.client = None
        self.session = None
        self._playwright = None
        self._browser = None
        self.page = None
        self._lock = asyncio.Lock()
        self.last_extract = None

    def reset(self):
        self.last_extract = None

    async def get_page(self):
        if self.client is None:
            self.client = AsyncStagehand(
                server="local",
                model_api_key=os.environ.get("OPENAI_API_KEY"),
                local_headless=False,
            )
            self.session = await self.client.sessions.start(
                model_name="openai/gpt-5.4-mini",
                browser={"type": "local", "launchOptions": {}},
                verbose=0,
            )
            self._playwright = await async_playwright().start()
            self._browser = await self._playwright.chromium.connect_over_cdp(self.session.data.cdp_url)
            context = self._browser.contexts[0] if self._browser.contexts else await self._browser.new_context()
            self.page = context.pages[0] if context.pages else await context.new_page()
        return self.session

    async def close(self):
        if self._browser:
            await self._browser.close()
            self._browser = None
        if self._playwright:
            await self._playwright.stop()
            self._playwright = None
        self.page = None
        if self.session:
            await self.session.end()
            self.session = None
        if self.client:
            await self.client.close()
            self.client = None


browser_session = BrowserSession()

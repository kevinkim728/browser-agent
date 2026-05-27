import os
from stagehand import AsyncStagehand


class BrowserSession:
    def __init__(self):
        self.client = None
        self.session = None

    async def get_session(self):
        if self.client is None:
            self.client = AsyncStagehand( # instatiates the class
                server="local",
                model_api_key=os.environ.get("OPENAI_API_KEY"),
                local_headless=False,
            )
            self.session = await self.client.sessions.start( # starts the browser
                model_name="openai/gpt-5.4-mini",
                browser={"type": "local", "launchOptions": {}},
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
    session = await browser_session.get_session()
    await session.navigate(url=url)
    return f"Navigated to {url}"

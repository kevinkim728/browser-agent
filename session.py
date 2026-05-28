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
            self.client = AsyncStagehand(
                server="local",
                model_api_key=os.environ.get("OPENAI_API_KEY"),
                local_headless=False,
            )
            self.session = await self.client.sessions.start(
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

from agents import Agent, function_tool
from session import navigate_to


@function_tool
async def navigate(url: str) -> str:
    return await navigate_to(url)


browser_agent = Agent(
    name="browser_agent",
    instructions="You are a browser automation agent. You can navigate to URLs to complete tasks.",
    tools=[navigate],
)


if __name__ == "__main__":
    import asyncio
    from agents import Runner
    from session import browser_session

    async def test():
        result = await Runner.run(browser_agent, "go to google.com")
        print(result.final_output)
        await browser_session.close()

    asyncio.run(test())

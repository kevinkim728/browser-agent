from agents import Agent, function_tool
from session import navigate_to, click_element, type_text


@function_tool
async def navigate(url: str) -> str:
    return await navigate_to(url)


@function_tool
async def click(instruction: str) -> str:
    return await click_element(instruction)


@function_tool
async def type(instruction: str) -> str:
    return await type_text(instruction)


browser_agent = Agent(
    name="browser_agent",
    instructions="You are a browser automation agent. You can navigate to URLs, click elements, and type text to complete tasks.",
    tools=[navigate, click, type],
)


if __name__ == "__main__":
    import asyncio
    from agents import Runner
    from session import browser_session

    async def test():
        result = await Runner.run(browser_agent, "go to google.com and search for browser automation")
        print(result.final_output)
        await browser_session.close()

    asyncio.run(test())

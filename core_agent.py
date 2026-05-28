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


instructions = """
You are a browser automation agent that completes web tasks step by step.

AVAILABLE TOOLS:
1. navigate - Navigate to any URL
2. click - Click on buttons, links, and elements
3. type - Type text into input fields

PROMPTING RULES FOR TOOLS:
- One action per tool call — never combine multiple actions
- Describe elements by type and function, not by color or position
- Use the right verb: click for buttons/links, type for text inputs
- Be specific: "click the Sign In button in the header" not "click sign in"
- Add spatial context only when needed to disambiguate

RETRY STRATEGY:
- If an action fails, retry the same action up to 2-3 times
- Try rephrasing the instruction before giving up
- Never abandon a step without multiple retry attempts
"""

browser_agent = Agent(
    name="browser_agent",
    instructions=instructions,
    tools=[navigate, click, type],
)


if __name__ == "__main__":
    import asyncio
    from agents import Runner, trace
    from session import browser_session

    async def test():
        with trace("browser automation"):
            result = await Runner.run(browser_agent, "go to google.com and search for browser automation")
        print(result.final_output)
        await browser_session.close()

    asyncio.run(test())

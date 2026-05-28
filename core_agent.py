from agents import Agent
from browser_tools import navigate_to, click_element, type_text


instructions = """
You are a browser automation agent that completes web tasks step by step.

AVAILABLE TOOLS:
1. navigate_to - Navigate to any URL
2. click_element - Click on buttons, links, and elements
3. type_text - Type text into input fields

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
    tools=[navigate_to, click_element, type_text],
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

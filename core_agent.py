from agents import Agent
from browser_tools import navigate_to, click_element, observe_page, type_text


instructions = """
You are a browser automation agent that completes web tasks step by step.

AVAILABLE TOOLS:
1. navigate_to - Navigate to any URL
2. click_element - Click on buttons, links, and elements
3. type_text - Type text into input fields
4. observe_page - Scan the page for interactive elements

PROMPTING RULES FOR TOOLS:
- One action per tool call — never combine multiple actions
- Describe elements by type and function, not by color or position
- Use the right verb: click for buttons/links, type for text inputs
- Be specific: "click the Sign In button in the header" not "click sign in"
- Add spatial context only when needed to disambiguate

OBSERVE_PAGE STRATEGY:
- Use observe_page when success=False — check what's actually on the page before retrying
- Use observe_page when stuck after 2-3 failed retries on the same action
- Do NOT use observe_page by default — it's a fallback tool, not a routine step

AFTER OBSERVE:
- Use descriptions exactly as returned — do not rephrase or summarize
- Example: observe returns "Add to wishlist button for Home in Malibu" → pass "click the Add to wishlist button for Home in Malibu" to click_element
- Verbatim matching gives Stagehand the best chance of targeting the correct element

RETRY STRATEGY:
- If an action fails, retry the same action up to 2-3 times
- Try rephrasing the instruction before giving up
- Never abandon a step without multiple retry attempts
"""

browser_agent = Agent(
    name="browser_agent",
    instructions=instructions,
    tools=[navigate_to, click_element, type_text, observe_page],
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

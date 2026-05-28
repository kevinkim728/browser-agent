from agents import function_tool
from session import browser_session


@function_tool
async def navigate_to(url: str) -> str:
    page = await browser_session.get_page()
    await page.navigate(url=url)
    return f"Navigated to {url}"


@function_tool
async def click_element(instruction: str) -> str:
    page = await browser_session.get_page()
    result = await page.act(input=instruction, timeout=10000)
    return result.data.result.message


@function_tool
async def type_text(instruction: str) -> str:
    page = await browser_session.get_page()
    result = await page.act(input=instruction, timeout=10000)
    return result.data.result.message

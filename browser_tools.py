import asyncio
import base64
from agents import function_tool, ToolOutputImage
from session import browser_session
from classes import ExecutionAction, ExtractedData


@function_tool
async def navigate_to(url: str) -> ExecutionAction:
    async with browser_session._lock:
        try:
            page = await browser_session.get_page()
            result = await page.navigate(url=url)
            await browser_session.page.wait_for_load_state("load")
            return ExecutionAction(
                success=result.success,
                action_type="navigate",
                current_url=browser_session.page.url,
                page_title=await browser_session.page.title(),
                instruction=url,
                execution_details=f"Navigated to {url}",
                page_changed=True,
            )
        except Exception as e:
            return ExecutionAction(
                success=False,
                action_type="navigate",
                current_url=browser_session.page.url if browser_session.page else "",
                page_title="",
                instruction=url,
                execution_details=f"Error: {str(e)}",
            )


@function_tool
async def click_element(instruction: str) -> ExecutionAction:
    async with browser_session._lock:
        try:
            page = await browser_session.get_page()
            url_before = browser_session.page.url
            result = await page.act(input=instruction, timeout=10000)
            await browser_session.page.wait_for_load_state("load")
            await asyncio.sleep(0.5)
            return ExecutionAction(
                success=result.data.result.success,
                action_type="click",
                current_url=browser_session.page.url,
                page_title=await browser_session.page.title(),
                instruction=instruction,
                execution_details=result.data.result.message,
                page_changed=browser_session.page.url != url_before,
                action_taken=result.data.result.action_description,
            )
        except Exception as e:
            return ExecutionAction(
                success=False,
                action_type="click",
                current_url=browser_session.page.url if browser_session.page else "",
                page_title="",
                instruction=instruction,
                execution_details=f"Error: {str(e)}",
            )


@function_tool
async def type_text(instruction: str) -> ExecutionAction:
    async with browser_session._lock:
        try:
            page = await browser_session.get_page()
            url_before = browser_session.page.url
            result = await page.act(input=instruction, timeout=10000)
            await browser_session.page.wait_for_load_state("load")
            await asyncio.sleep(0.5)
            return ExecutionAction(
                success=result.data.result.success,
                action_type="type",
                current_url=browser_session.page.url,
                page_title=await browser_session.page.title(),
                instruction=instruction,
                execution_details=result.data.result.message,
                page_changed=browser_session.page.url != url_before,
                action_taken=result.data.result.action_description,
            )
        except Exception as e:
            return ExecutionAction(
                success=False,
                action_type="type",
                current_url=browser_session.page.url if browser_session.page else "",
                page_title="",
                instruction=instruction,
                execution_details=f"Error: {str(e)}",
            )


@function_tool
async def observe_page(instruction: str) -> ExecutionAction:
    """Scan the page for interactive elements to click, type into, or interact with. Use this to find elements, not to answer questions."""
    async with browser_session._lock:
        try:
            page = await browser_session.get_page()
            result = await page.observe(instruction=instruction)
            return ExecutionAction(
                success=result.success,
                action_type="observe",
                current_url=browser_session.page.url,
                page_title=await browser_session.page.title(),
                instruction=instruction,
                execution_details="Page observation completed",
                observe_results=[item.description for item in result.data.result],
            )
        except Exception as e:
            return ExecutionAction(
                success=False,
                action_type="observe",
                current_url=browser_session.page.url if browser_session.page else "",
                page_title="",
                instruction=instruction,
                execution_details=f"Error: {str(e)}",
            )


@function_tool
async def extract_page(instruction: str) -> ExecutionAction:
    """Extract structured data from the page such as listings, prices, titles, and URLs. Use this to answer questions — never use observe_page for this."""
    async with browser_session._lock:
        try:
            page = await browser_session.get_page()
            await browser_session.page.wait_for_load_state("load")
            await asyncio.sleep(1.5)
            result = await page.extract(instruction=instruction, schema=ExtractedData, options={"timeout": 20000})
            return ExecutionAction(
                success=result.success,
                action_type="extract",
                current_url=browser_session.page.url,
                page_title=await browser_session.page.title(),
                instruction=instruction,
                execution_details="Page extraction completed",
                extract_data=result.data.result.items,
            )
        except Exception as e:
            return ExecutionAction(
                success=False,
                action_type="extract",
                current_url=browser_session.page.url if browser_session.page else "",
                page_title="",
                instruction=instruction,
                execution_details=f"Error: {str(e)}",
            )


@function_tool
async def press_key(instruction: str) -> ExecutionAction:
    async with browser_session._lock:
        try:
            page = await browser_session.get_page()
            url_before = browser_session.page.url
            result = await page.act(input=instruction, timeout=10000)
            await browser_session.page.wait_for_load_state("load")
            await asyncio.sleep(0.5)
            return ExecutionAction(
                success=result.data.result.success,
                action_type="press",
                current_url=browser_session.page.url,
                page_title=await browser_session.page.title(),
                instruction=instruction,
                execution_details=result.data.result.message,
                page_changed=browser_session.page.url != url_before,
                action_taken=result.data.result.action_description,
            )
        except Exception as e:
            return ExecutionAction(
                success=False,
                action_type="press",
                current_url=browser_session.page.url if browser_session.page else "",
                page_title="",
                instruction=instruction,
                execution_details=f"Error: {str(e)}",
            )


@function_tool
async def select_option(instruction: str) -> ExecutionAction:
    async with browser_session._lock:
        try:
            page = await browser_session.get_page()
            url_before = browser_session.page.url
            result = await page.act(input=instruction, timeout=10000)
            await browser_session.page.wait_for_load_state("load")
            await asyncio.sleep(0.5)
            return ExecutionAction(
                success=result.data.result.success,
                action_type="select",
                current_url=browser_session.page.url,
                page_title=await browser_session.page.title(),
                instruction=instruction,
                execution_details=result.data.result.message,
                page_changed=browser_session.page.url != url_before,
                action_taken=result.data.result.action_description,
            )
        except Exception as e:
            return ExecutionAction(
                success=False,
                action_type="select",
                current_url=browser_session.page.url if browser_session.page else "",
                page_title="",
                instruction=instruction,
                execution_details=f"Error: {str(e)}",
            )


@function_tool
async def screenshot_page() -> ToolOutputImage:
    async with browser_session._lock:
        screenshot_bytes = await browser_session.page.screenshot()
        base64_image = base64.b64encode(screenshot_bytes).decode("utf-8")
        return ToolOutputImage(image_url=f"data:image/png;base64,{base64_image}")

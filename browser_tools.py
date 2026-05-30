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
            browser_session.last_extract = None
            print(f"\n[navigate] {url}")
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
            print(f"\n[navigate] {url} — ERROR: {e}")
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
            page_changed = browser_session.page.url != url_before
            print(f"\n[click] \"{instruction}\"")
            print(f"  → {result.data.result.action_description}  (page changed: {'yes' if page_changed else 'no'})")
            return ExecutionAction(
                success=result.data.result.success,
                action_type="click",
                current_url=browser_session.page.url,
                page_title=await browser_session.page.title(),
                instruction=instruction,
                execution_details=result.data.result.message,
                page_changed=page_changed,
                action_taken=result.data.result.action_description,
            )
        except Exception as e:
            print(f"\n[click] \"{instruction}\" — ERROR: {e}")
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
            page_changed = browser_session.page.url != url_before
            print(f"\n[type] \"{instruction}\"")
            print(f"  → {result.data.result.action_description}  (page changed: {'yes' if page_changed else 'no'})")
            return ExecutionAction(
                success=result.data.result.success,
                action_type="type",
                current_url=browser_session.page.url,
                page_title=await browser_session.page.title(),
                instruction=instruction,
                execution_details=result.data.result.message,
                page_changed=page_changed,
                action_taken=result.data.result.action_description,
            )
        except Exception as e:
            print(f"\n[type] \"{instruction}\" — ERROR: {e}")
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
            descriptions = [item.description for item in result.data.result]
            print(f"\n[observe] \"{instruction}\"")
            for d in descriptions[:10]:
                print(f"  · {d}")
            if len(descriptions) > 10:
                print(f"  · ... ({len(descriptions) - 10} more)")
            return ExecutionAction(
                success=result.success,
                action_type="observe",
                current_url=browser_session.page.url,
                page_title=await browser_session.page.title(),
                instruction=instruction,
                execution_details="Page observation completed",
                observe_results=descriptions,
            )
        except Exception as e:
            print(f"\n[observe] \"{instruction}\" — ERROR: {e}")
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
            items = result.data.result.items
            print(f"\n[extract] \"{instruction}\"")
            print(f"  items: {len(items)}")
            for item in items[:10]:
                price_str = f"${item.price}" if item.price is not None else "no price"
                url_str = item.url or "no url"
                print(f"  · {item.title} | {price_str} | {url_str}")
            if len(items) > 10:
                print(f"  · ... ({len(items) - 10} more)")
            browser_session.last_extract = items
            return ExecutionAction(
                success=result.success,
                action_type="extract",
                current_url=browser_session.page.url,
                page_title=await browser_session.page.title(),
                instruction=instruction,
                execution_details="Page extraction completed",
                extract_data=items,
            )
        except Exception as e:
            print(f"\n[extract] \"{instruction}\" — ERROR: {e}")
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
            page_changed = browser_session.page.url != url_before
            print(f"\n[press] \"{instruction}\"")
            print(f"  → {result.data.result.action_description}  (page changed: {'yes' if page_changed else 'no'})")
            return ExecutionAction(
                success=result.data.result.success,
                action_type="press",
                current_url=browser_session.page.url,
                page_title=await browser_session.page.title(),
                instruction=instruction,
                execution_details=result.data.result.message,
                page_changed=page_changed,
                action_taken=result.data.result.action_description,
            )
        except Exception as e:
            print(f"\n[press] \"{instruction}\" — ERROR: {e}")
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
            page_changed = browser_session.page.url != url_before
            print(f"\n[select] \"{instruction}\"")
            print(f"  → {result.data.result.action_description}  (page changed: {'yes' if page_changed else 'no'})")
            return ExecutionAction(
                success=result.data.result.success,
                action_type="select",
                current_url=browser_session.page.url,
                page_title=await browser_session.page.title(),
                instruction=instruction,
                execution_details=result.data.result.message,
                page_changed=page_changed,
                action_taken=result.data.result.action_description,
            )
        except Exception as e:
            print(f"\n[select] \"{instruction}\" — ERROR: {e}")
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
        print("\n[screenshot] taken")
        screenshot_bytes = await browser_session.page.screenshot()
        base64_image = base64.b64encode(screenshot_bytes).decode("utf-8")
        return ToolOutputImage(image_url=f"data:image/png;base64,{base64_image}")
